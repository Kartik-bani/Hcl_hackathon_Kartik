from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Depends
from sqlalchemy.orm import Session
from datetime import datetime
from fastapi.responses import FileResponse
from app.database import get_db
from app.models import KycDocument
from app.schemas import KycResponse
from app.auth import verify_token

router = APIRouter()

@router.post("/upload_kyc", tags=["KYC"])
async def upload_kyc(user_id: int = Form(...), name: str = Form(...), age: int = Form(...),
                     phone_number: str = Form(...), unique_id: str = Form(...),
                     document_type: str = Form(...), file: UploadFile = File(...),
                     db: Session = Depends(get_db)):
    if db.query(KycDocument).filter(KycDocument.unique_id == unique_id).first():
        raise HTTPException(status_code=400, detail="KYC with this unique ID already exists")
    file_location = f"uploads/{file.filename}"
    with open(file_location, "wb") as f:
        f.write(await file.read())
    new_kyc = KycDocument(user_id=user_id, name=name, age=age, phone_number=phone_number,
                          unique_id=unique_id, document_type=document_type,
                          file_path=file_location, uploaded_at=datetime.utcnow())
    db.add(new_kyc)
    db.commit()
    db.refresh(new_kyc)
    return {"message": "KYC uploaded successfully!", "kyc_id": new_kyc.id}

@router.get("/kyc/user/{user_id}", response_model=list[KycResponse], tags=["KYC"])
def list_kyc(user_id: int, db: Session = Depends(get_db)):
    return db.query(KycDocument).filter(KycDocument.user_id == user_id).all()

@router.get("/kyc/{kyc_id}", response_model=KycResponse, tags=["KYC"])
def get_kyc(kyc_id: int, db: Session = Depends(get_db)):
    kyc = db.query(KycDocument).filter(KycDocument.id == kyc_id).first()
    if not kyc:
        raise HTTPException(status_code=404, detail="KYC document not found")
    return kyc

@router.get("/kyc/download/{kyc_id}", tags=["KYC"])
def download_kyc(kyc_id: int, db: Session = Depends(get_db)):
    kyc = db.query(KycDocument).filter(KycDocument.id == kyc_id).first()
    if not kyc:
        raise HTTPException(status_code=404, detail="KYC document not found")
    return FileResponse(kyc.file_path, media_type="application/octet-stream", filename=kyc.file_path.split("/")[-1])

@router.delete("/kyc/{kyc_id}", tags=["KYC"])
def delete_kyc(kyc_id: int, db: Session = Depends(get_db)):
    kyc = db.query(KycDocument).filter(KycDocument.id == kyc_id).first()
    if not kyc:
        raise HTTPException(status_code=404, detail="KYC document not found")
    import os
    if os.path.exists(kyc.file_path):
        os.remove(kyc.file_path)
    db.delete(kyc)
    db.commit()
    return {"message": "KYC document deleted successfully."}
