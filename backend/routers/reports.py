from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schemas import Packaging, Sale, Supply, Report
from models import SaleCreate, SupplyCreate, Report, UserInDB
from utils import calculate_franchise, calculate_courier, export_text, export_pdf
from dependencies import get_current_user, get_current_franchise, get_current_courier, get_current_admin

router = APIRouter()

@router.post("/franchise", response_model=Report)
def create_franchise_report(sale: SaleCreate, db: Session = Depends(get_db), current_user: UserInDB = Depends(get_current_franchise)):
    new_sale = Sale(**sale.dict(), franchise_id=current_user.id)
    db.add(new_sale)
    db.commit()
    # Fetch related
    sales = db.query(Sale).filter(Sale.franchise_id == current_user.id).all()
    packagings = {p.id: p for p in db.query(Packaging).all()}  # Dict for quick access
    text, _ = calculate_franchise(sales, packagings)
    new_report = Report(user_id=current_user.id, type="franchise", text=text)
    db.add(new_report)
    db.commit()
    return new_report

@router.post("/courier", response_model=Report)
def create_courier_report(supply: SupplyCreate, db: Session = Depends(get_db), current_user: UserInDB = Depends(get_current_courier)):
    new_supply = Supply(**supply.dict(), courier_id=current_user.id)
    db.add(new_supply)
    db.commit()
    supplies = db.query(Supply).filter(Supply.courier_id == current_user.id).all()
    sales = db.query(Sale).filter(Sale.franchise_id == current_user.id).all()  # Adapt if needed
    packagings = {p.id: p for p in db.query(Packaging).all()}
    text, _ = calculate_courier(supplies, sales, packagings)
    new_report = Report(user_id=current_user.id, type="courier", text=text)
    db.add(new_report)
    db.commit()
    return new_report

@router.get("/history")
def get_history(db: Session = Depends(get_db), current_user: UserInDB = Depends(get_current_user)):
    reports = db.query(Report).filter(Report.user_id == current_user.id).order_by(Report.timestamp).all()
    return [{"timestamp": r.timestamp, "text": r.text} for r in reports]

@router.get("/export/{report_id}/text")
def export_report_text(report_id: int, db: Session = Depends(get_db), current_user: UserInDB = Depends(get_current_user)):
    report = db.query(Report).filter(Report.id == report_id, Report.user_id == current_user.id).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    return export_text(report.text)

@router.get("/export/{report_id}/pdf")
def export_report_pdf(report_id: int, db: Session = Depends(get_db), current_user: UserInDB = Depends(get_current_user)):
    report = db.query(Report).filter(Report.id == report_id, Report.user_id == current_user.id).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    return export_pdf(report.text)