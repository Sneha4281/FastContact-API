from model.model import ContactBase,UpdateBase,DeleteBase,Read_contactBase
from configuration.conf import Contact_conf
from handler.contact_handler import Contact_info_detail
from fastapi import APIRouter

router=APIRouter()
c=Contact_info_detail()

@router.post(Contact_conf.create_contact)
def create_contact_info(data:ContactBase):
    try:
        return c.contact_info(data)
    except Exception as e:
        return{
            "message":str(e),
        }

@router.get(Contact_conf.fetch_contact)
def fetch_all_contacts():
    try:
        return c.get_all_contacts()
    except Exception as e:
        return{
            "message":str(e),
        }
@router.post(Contact_conf.update_contact)
def update_contact_info(data:UpdateBase):
    try:
        return c.update_info(data)
    except Exception as e:
        return {
            "message":str(e),
        }
@router.post(Contact_conf.delete_contact)
def delete_contact_info(data:DeleteBase):
    try:
        return c.delete_info(data)
    except Exception as e:
        return {
            "message":str(e),
        }

@router.post(Contact_conf.read_contact)
def read_contact_info(data:Read_contactBase):
    try:
        offset=(data.page-1) * data.rec_size
        limit=data.rec_size
        return c.read_info(offset=offset,limit=limit)

    except Exception as e:
        return {
            "message":str(e),
        }