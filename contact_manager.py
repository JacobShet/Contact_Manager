from sqlalchemy import create_engine, String, Boolean
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session
from typing import Optional

engine = create_engine("sqlite:///contact_manager.db")

class Base(DeclarativeBase):
    pass

class Contact(Base):
    __tablename__ = "contacts"

    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(100), nullable=False)
    last_name: Mapped[str] = mapped_column(String(200), nullable=False)
    email: Mapped[str] = mapped_column(String(200), unique=True, nullable=False)
    phone: Mapped[Optional[str]] = mapped_column(String(20))
    favorite: Mapped[bool] = mapped_column(Boolean, default=False)

    def __repr__(self):
        favorite_status= "Favorited" if self.favorite else "Not Favorited"
        return f"   '{self.first_name} {self.last_name}', '{self.email}', {self.phone}, '{favorite_status}'"

Base.metadata.create_all(engine)

def add_contact(first_name, last_name, email, phone=None):
    """Add a new contact and save it to the database"""
    with Session(engine) as session:
        contact = Contact(first_name=first_name, last_name=last_name, email=email, phone=phone)
        session.add(contact)
        session.commit()
        session.refresh(contact)
        return

add_contact("Marcus", "Reed", "marcus.reed@email.com", "501-555-0142")
add_contact("Emily", "Carter", "emily.carter@email.com")
add_contact("Daniel", "Brooks", "daniel.brooks@email.com", "417-555-0186")
add_contact("Sophia", "Mitchell", "sophia.mitchell@email.com", "870-555-0127")
add_contact("James", "Parker", "james.parker@email.com")
add_contact("Olivia", "Bennet", "olivia.bennet@email.com", "314-555-0169")
add_contact("Ethan", "Collins", "ethan.collins@email.com")
add_contact("Ava", "Morgan", "ava.morgan@email.com", "901-555-0138")
add_contact("Noah", "Foster", "noah.foster@email.com", "479-555-0194")
add_contact("Isabella", "Hayes", "isabella.hayes@email.com")


def list_contacts():
    """Display all contacts."""
    with Session(engine) as session:
        return session.query(Contact).order_by(Contact.last_name).all()

def find_contact(email):
    """Retrieve a contact via email."""
    with Session(engine) as session:
        contact = session.query(Contact).filter_by(email=email).first()
        return contact


def update_phone(email, new_phone):
    """Update a contact's phone number."""
    with Session(engine) as session:
        contact = session.query(Contact).filter_by(email=email).first()
        if contact is None:
            print(f"    Contact with email '{email}' not found!")
            return
        old_phone = contact.phone
        contact.phone = new_phone
        session.commit()
        print(f"    Updated: ({old_phone} -> {new_phone})")

def toggle_favorite(email):
    """Toggle a contact's favorite status."""
    with Session(engine) as session:
        contact = session.query(Contact).filter_by(email=email).first()
        if contact is None:
            print(f"    Contact with email '{email}' not found!")
            return
        if not contact.favorite:
            contact.favorite = True
        else:
            contact.favorite = False
        session.commit()
        print("Favorites updated!")

def delete_contact(email):
    """Delete a contact found by email."""
    with Session(engine) as session:
        contact = session.query(Contact).filter_by(email=email).first()
        if contact is None:
            print(f"    Contact with email '{email}' not found!")
            return
        session.delete(contact)
        session.commit()
        print(f"    Deleted: {contact}")

for contact in list_contacts():
    print(f"{contact}")

print("\n=== Finding a contact ===")
print(find_contact("james.parker@email.com"))

print("\n=== Updating a Contact's Phone Number ===")
update_phone("marcus.reed@email.com", "555-555-5555")

print("\n=== Toggle Favorite ===")
toggle_favorite("daniel.brooks@email.com")

print("\n=== Deleting a contact ===")
delete_contact("james.parker@email.com")

print("\n=== New list ===")
for contact in list_contacts():
    print(f"{contact}")