"""Database layer for Stage & Sounds (musicfestivaldb).

How it works:
- Reads SUPABASE_URL and SUPABASE_KEY from .env (in project root or backend/).
- When both are present, every query goes directly to your Supabase tables
  (roles, users, festivals, artists, concerts, concert_artists, tickets).
- When empty, it falls back to in-memory demo data with the exact same structure.
"""

from copy import deepcopy
import os
from dotenv import load_dotenv

load_dotenv()
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

SUPABASE_URL = os.getenv("SUPABASE_URL", "").strip()
SUPABASE_KEY = os.getenv("SUPABASE_KEY", "").strip()

supabase = None
if SUPABASE_URL and SUPABASE_KEY:
    from supabase import create_client

    supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


# ------------------------------------------------------------------
# Demo data (mirrors your SQL seed data when Supabase is not connected)
# ------------------------------------------------------------------

ROLES = [
    {"role_id": 1, "role_name": "Admin"},
    {"role_id": 2, "role_name": "Event Manager"},
    {"role_id": 3, "role_name": "Ticket Officer"},
    {"role_id": 4, "role_name": "Customer"},
]

USERS = [
    {"user_id": 101, "username": "administrator", "password": "admin12345",
     "full_name": "Sarah Wellington", "email": "sarah@festival.com", "role_id": 1},
    {"user_id": 102, "username": "headmanager", "password": "hmanager123",
     "full_name": "Michael Timwoods", "email": "michael@festival.com", "role_id": 2},
    {"user_id": 103, "username": "ticket_admin", "password": "ticket1234",
     "full_name": "Tyson Fury", "email": "emma@festival.com", "role_id": 3},
    {"user_id": 104, "username": "james00", "password": "customer123",
     "full_name": "James Smith", "email": "james@gmail.com", "role_id": 4},
    {"user_id": 106, "username": "oliviaT", "password": "customer123",
     "full_name": "Olivia Taylor", "email": "olivia@gmail.com", "role_id": 4},
    {"user_id": 107, "username": "Tayskippp", "password": "customer123",
     "full_name": "Tay Skipp", "email": "skippp@gmail.com", "role_id": 4},
    {"user_id": 108, "username": "KingT07", "password": "customer123",
     "full_name": "Tomi King", "email": "kingT@gmail.com", "role_id": 4},
    {"user_id": 109, "username": "Emi_white", "password": "customer123",
     "full_name": "Emily White", "email": "Emily@gmail.com", "role_id": 4},
    {"user_id": 110, "username": "GreenN", "password": "customer123",
     "full_name": "Noah Green", "email": "Green@gmail.com", "role_id": 4},
    {"user_id": 111, "username": "deleali01", "password": "customer123",
     "full_name": "Dele Ali", "email": "alidele@gmail.com", "role_id": 4},
    {"user_id": 112, "username": "Sophia04", "password": "customer123",
     "full_name": "Sophia Clark", "email": "Sclark@gmail.com", "role_id": 4},
]

FESTIVALS = [
    {"festival_id": 1, "festival_name": "Summer Beats Festival", "location": "Miami",
     "start_date": "2026-06-12", "end_date": "2026-06-14"},
    {"festival_id": 2, "festival_name": "Rock Nation Live", "location": "Los Angeles",
     "start_date": "2026-07-20", "end_date": "2026-07-22"},
    {"festival_id": 3, "festival_name": "Jazz in the Park", "location": "Chicago",
     "start_date": "2026-08-05", "end_date": "2026-08-06"},
    {"festival_id": 4, "festival_name": "Afro Nation", "location": "Portugal",
     "start_date": "2026-10-29", "end_date": "2026-11-01"},
    {"festival_id": 5, "festival_name": "Detty December", "location": "Nigeria",
     "start_date": "2026-12-20", "end_date": "2026-12-24"},
]

ARTISTS = [
    {"artist_id": 301, "artist_name": "Taylor Swift", "genre": "Pop", "country": "USA"},
    {"artist_id": 302, "artist_name": "Electric Pulse", "genre": "EDM", "country": "UK"},
    {"artist_id": 303, "artist_name": "The Rockers", "genre": "Rock", "country": "USA"},
    {"artist_id": 304, "artist_name": "Jazz Masters", "genre": "Jazz", "country": "Canada"},
    {"artist_id": 305, "artist_name": "Wizkid", "genre": "Afrobeats", "country": "Nigeria"},
]

CONCERTS = [
    {"concert_id": 201, "festival_id": 1, "concert_name": "Opening Night Concert",
     "venue": "Madison Arena", "concert_date": "2026-06-12 18:00:00"},
    {"concert_id": 202, "festival_id": 1, "concert_name": "Summer Pop Show",
     "venue": "Madison Arena", "concert_date": "2026-06-13 19:00:00"},
    {"concert_id": 203, "festival_id": 2, "concert_name": "Rock Legends Concert",
     "venue": "Sunset Stadium", "concert_date": "2026-07-20 20:00:00"},
    {"concert_id": 204, "festival_id": 3, "concert_name": "Evening Jazz Session",
     "venue": "Chicago Park Hall", "concert_date": "2026-08-05 19:30:00"},
    {"concert_id": 205, "festival_id": 4, "concert_name": "AfroPOP Night",
     "venue": "Casa da Musica", "concert_date": "2026-10-29 21:00:00"},
    {"concert_id": 206, "festival_id": 5, "concert_name": "December Nights",
     "venue": "T B Square", "concert_date": "2026-12-20 21:00:00"},
]

CONCERT_ARTISTS = [
    {"concert_artist_id": 1, "concert_id": 201, "artist_id": 301, "performance_time": "2026-06-12 18:30:00"},
    {"concert_artist_id": 2, "concert_id": 202, "artist_id": 301, "performance_time": "2026-06-13 19:30:00"},
    {"concert_artist_id": 3, "concert_id": 203, "artist_id": 303, "performance_time": "2026-07-20 20:15:00"},
    {"concert_artist_id": 4, "concert_id": 204, "artist_id": 304, "performance_time": "2026-08-05 19:45:00"},
    {"concert_artist_id": 5, "concert_id": 205, "artist_id": 302, "performance_time": "2026-10-29 21:15:00"},
    {"concert_artist_id": 6, "concert_id": 206, "artist_id": 305, "performance_time": "2026-12-20 22:00:00"},
]

TICKETS = [
    {"ticket_id": 5001, "concert_id": 201, "customer_name": "James Smith",
     "ticket_type": "VIP", "price": 150.00, "purchase_date": "2026-05-10"},
    {"ticket_id": 5002, "concert_id": 201, "customer_name": "Olivia Taylor",
     "ticket_type": "Regular", "price": 75.00, "purchase_date": "2026-05-12"},
    {"ticket_id": 5003, "concert_id": 202, "customer_name": "Tay Skipp",
     "ticket_type": "VIP", "price": 150.00, "purchase_date": "2026-05-18"},
    {"ticket_id": 5004, "concert_id": 203, "customer_name": "Emily White",
     "ticket_type": "Regular", "price": 85.00, "purchase_date": "2026-06-22"},
    {"ticket_id": 5005, "concert_id": 203, "customer_name": "Emily White",
     "ticket_type": "Regular", "price": 85.00, "purchase_date": "2026-06-22"},
    {"ticket_id": 5006, "concert_id": 204, "customer_name": "Noah Green",
     "ticket_type": "Regular", "price": 70.00, "purchase_date": "2026-07-01"},
    {"ticket_id": 5007, "concert_id": 205, "customer_name": "Sophia Clark",
     "ticket_type": "VIP", "price": 180.00, "purchase_date": "2026-08-20"},
    {"ticket_id": 5008, "concert_id": 206, "customer_name": "Dele Ali",
     "ticket_type": "Regular", "price": 95.00, "purchase_date": "2026-08-23"},
    {"ticket_id": 5009, "concert_id": 206, "customer_name": "Tomi King",
     "ticket_type": "Regular", "price": 95.00, "purchase_date": "2026-10-16"},
]


# ------------------------------------------------------------------
# Helper functions
# ------------------------------------------------------------------

def _next_id(rows, pk_name):
    return max((row[pk_name] for row in rows), default=0) + 1


def _find_by_pk(rows, pk_name, value):
    return next((row for row in rows if row[pk_name] == value), None)


def is_supabase_connected():
    return supabase is not None


# ------------------------------------------------------------------
# ROLES
# ------------------------------------------------------------------

def get_roles():
    if supabase:
        return supabase.table("roles").select("*").order("role_id").execute().data
    return deepcopy(ROLES)


def get_role_by_id(role_id):
    if supabase:
        rows = supabase.table("roles").select("*").eq("role_id", role_id).execute().data
        return rows[0] if rows else None
    role = _find_by_pk(ROLES, "role_id", role_id)
    return deepcopy(role) if role else None


# ------------------------------------------------------------------
# USERS
# ------------------------------------------------------------------

def _attach_role_name(user_row, roles_by_id):
    safe_user = {k: v for k, v in user_row.items() if k != "password"}
    safe_user["role_name"] = roles_by_id.get(safe_user["role_id"], "Unknown")
    return safe_user


def get_users():
    roles_by_id = {role["role_id"]: role["role_name"] for role in get_roles()}
    if supabase:
        rows = (
            supabase.table("users")
            .select("user_id, username, full_name, email, role_id")
            .order("user_id")
            .execute()
            .data
        )
        return [_attach_role_name(row, roles_by_id) for row in rows]
    return [_attach_role_name(user, roles_by_id) for user in USERS]


def get_user_by_id(user_id):
    roles_by_id = {role["role_id"]: role["role_name"] for role in get_roles()}
    if supabase:
        rows = (
            supabase.table("users")
            .select("user_id, username, full_name, email, role_id")
            .eq("user_id", user_id)
            .execute()
            .data
        )
        return _attach_role_name(rows[0], roles_by_id) if rows else None
    user = _find_by_pk(USERS, "user_id", user_id)
    return _attach_role_name(user, roles_by_id) if user else None


def get_user_by_username(username):
    roles_by_id = {role["role_id"]: role["role_name"] for role in get_roles()}
    if supabase:
        rows = (
            supabase.table("users")
            .select("user_id, username, full_name, email, role_id")
            .eq("username", username)
            .execute()
            .data
        )
        return _attach_role_name(rows[0], roles_by_id) if rows else None
    user = next((u for u in USERS if u["username"] == username), None)
    return _attach_role_name(user, roles_by_id) if user else None


def authenticate_user(username, password):
    if supabase:
        rows = (
            supabase.table("users")
            .select("user_id")
            .eq("username", username)
            .eq("password", password)
            .execute()
            .data
        )
        return get_user_by_id(rows[0]["user_id"]) if rows else None
    user = next(
        (u for u in USERS if u["username"] == username and u["password"] == password),
        None,
    )
    return get_user_by_id(user["user_id"]) if user else None


def add_user(username, password, full_name, email, role_id):
    if supabase:
        created = (
            supabase.table("users")
            .insert({
                "username": username,
                "password": password,
                "full_name": full_name,
                "email": email,
                "role_id": role_id,
            })
            .execute()
            .data[0]
        )
        return get_user_by_id(created["user_id"])

    user = {
        "user_id": _next_id(USERS, "user_id"),
        "username": username,
        "password": password,
        "full_name": full_name,
        "email": email,
        "role_id": role_id,
    }
    USERS.append(user)
    return get_user_by_id(user["user_id"])


def update_user(user_id, username, password, full_name, email, role_id):
    if supabase:
        if not get_user_by_id(user_id):
            return None
        fields = {
            "username": username,
            "full_name": full_name,
            "email": email,
            "role_id": role_id,
        }
        if password:
            fields["password"] = password
        supabase.table("users").update(fields).eq("user_id", user_id).execute()
        return get_user_by_id(user_id)

    user = _find_by_pk(USERS, "user_id", user_id)
    if not user:
        return None
    user.update({
        "username": username,
        "full_name": full_name,
        "email": email,
        "role_id": role_id,
    })
    if password:
        user["password"] = password
    return get_user_by_id(user_id)


def delete_user(user_id):
    if supabase:
        if not get_user_by_id(user_id):
            return False
        supabase.table("users").delete().eq("user_id", user_id).execute()
        return True

    global USERS
    before = len(USERS)
    USERS = [u for u in USERS if u["user_id"] != user_id]
    return len(USERS) < before


# ------------------------------------------------------------------
# FESTIVALS
# ------------------------------------------------------------------

def get_festivals():
    if supabase:
        return supabase.table("festivals").select("*").order("festival_id").execute().data
    return deepcopy(FESTIVALS)


def get_festival_by_id(festival_id):
    if supabase:
        rows = supabase.table("festivals").select("*").eq("festival_id", festival_id).execute().data
        return rows[0] if rows else None
    festival = _find_by_pk(FESTIVALS, "festival_id", festival_id)
    return deepcopy(festival) if festival else None


def add_festival(festival_name, location, start_date, end_date):
    if supabase:
        return (
            supabase.table("festivals")
            .insert({
                "festival_name": festival_name,
                "location": location,
                "start_date": str(start_date),
                "end_date": str(end_date),
            })
            .execute()
            .data[0]
        )

    festival = {
        "festival_id": _next_id(FESTIVALS, "festival_id"),
        "festival_name": festival_name,
        "location": location,
        "start_date": str(start_date),
        "end_date": str(end_date),
    }
    FESTIVALS.append(festival)
    return deepcopy(festival)


def update_festival(festival_id, festival_name, location, start_date, end_date):
    if supabase:
        if not get_festival_by_id(festival_id):
            return None
        return (
            supabase.table("festivals")
            .update({
                "festival_name": festival_name,
                "location": location,
                "start_date": str(start_date),
                "end_date": str(end_date),
            })
            .eq("festival_id", festival_id)
            .execute()
            .data[0]
        )

    festival = _find_by_pk(FESTIVALS, "festival_id", festival_id)
    if not festival:
        return None
    festival.update({
        "festival_name": festival_name,
        "location": location,
        "start_date": str(start_date),
        "end_date": str(end_date),
    })
    return deepcopy(festival)


def delete_festival(festival_id):
    if supabase:
        if not get_festival_by_id(festival_id):
            return False
        # Delete child rows first so foreign keys without ON DELETE CASCADE never block deletion
        concerts = supabase.table("concerts").select("concert_id").eq("festival_id", festival_id).execute().data
        for concert in concerts:
            cid = concert["concert_id"]
            supabase.table("tickets").delete().eq("concert_id", cid).execute()
            supabase.table("concert_artists").delete().eq("concert_id", cid).execute()
        supabase.table("concerts").delete().eq("festival_id", festival_id).execute()
        supabase.table("festivals").delete().eq("festival_id", festival_id).execute()
        return True

    global FESTIVALS, CONCERTS, CONCERT_ARTISTS, TICKETS
    if not _find_by_pk(FESTIVALS, "festival_id", festival_id):
        return False
    concert_ids = {c["concert_id"] for c in CONCERTS if c["festival_id"] == festival_id}
    FESTIVALS = [f for f in FESTIVALS if f["festival_id"] != festival_id]
    CONCERTS = [c for c in CONCERTS if c["concert_id"] not in concert_ids]
    CONCERT_ARTISTS = [link for link in CONCERT_ARTISTS if link["concert_id"] not in concert_ids]
    TICKETS = [t for t in TICKETS if t["concert_id"] not in concert_ids]
    return True


# ------------------------------------------------------------------
# ARTISTS
# ------------------------------------------------------------------

def get_artists():
    if supabase:
        return supabase.table("artists").select("*").order("artist_id").execute().data
    return deepcopy(ARTISTS)


def get_artist_by_id(artist_id):
    if supabase:
        rows = supabase.table("artists").select("*").eq("artist_id", artist_id).execute().data
        return rows[0] if rows else None
    artist = _find_by_pk(ARTISTS, "artist_id", artist_id)
    return deepcopy(artist) if artist else None


def add_artist(artist_name, genre, country):
    if supabase:
        return (
            supabase.table("artists")
            .insert({"artist_name": artist_name, "genre": genre, "country": country})
            .execute()
            .data[0]
        )

    artist = {
        "artist_id": _next_id(ARTISTS, "artist_id"),
        "artist_name": artist_name,
        "genre": genre,
        "country": country,
    }
    ARTISTS.append(artist)
    return deepcopy(artist)


def update_artist(artist_id, artist_name, genre, country):
    if supabase:
        if not get_artist_by_id(artist_id):
            return None
        return (
            supabase.table("artists")
            .update({"artist_name": artist_name, "genre": genre, "country": country})
            .eq("artist_id", artist_id)
            .execute()
            .data[0]
        )

    artist = _find_by_pk(ARTISTS, "artist_id", artist_id)
    if not artist:
        return None
    artist.update({"artist_name": artist_name, "genre": genre, "country": country})
    return deepcopy(artist)


def delete_artist(artist_id):
    if supabase:
        if not get_artist_by_id(artist_id):
            return False
        supabase.table("concert_artists").delete().eq("artist_id", artist_id).execute()
        supabase.table("artists").delete().eq("artist_id", artist_id).execute()
        return True

    global ARTISTS, CONCERT_ARTISTS
    if not _find_by_pk(ARTISTS, "artist_id", artist_id):
        return False
    ARTISTS = [a for a in ARTISTS if a["artist_id"] != artist_id]
    CONCERT_ARTISTS = [link for link in CONCERT_ARTISTS if link["artist_id"] != artist_id]
    return True


# ------------------------------------------------------------------
# CONCERTS
# ------------------------------------------------------------------

def get_concerts():
    festivals = {f["festival_id"]: f["festival_name"] for f in get_festivals()}
    artists = {a["artist_id"]: a["artist_name"] for a in get_artists()}

    if supabase:
        concerts_raw = supabase.table("concerts").select("*").order("concert_id").execute().data
        links = supabase.table("concert_artists").select("*").execute().data
    else:
        concerts_raw = deepcopy(CONCERTS)
        links = CONCERT_ARTISTS

    results = []
    for concert in concerts_raw:
        item = dict(concert)
        item["festival_name"] = festivals.get(concert["festival_id"], "Festival deleted")
        artist_ids = [link["artist_id"] for link in links if link["concert_id"] == concert["concert_id"]]
        item["artists"] = [artists[aid] for aid in artist_ids if aid in artists]
        results.append(item)
    return results


def get_concert_by_id(concert_id):
    return next((c for c in get_concerts() if c["concert_id"] == concert_id), None)


def _save_concert_artists(concert_id, artist_ids, performance_time):
    valid_ids = {artist["artist_id"] for artist in get_artists()}
    clean_ids = [aid for aid in dict.fromkeys(artist_ids) if aid in valid_ids]

    if supabase:
        supabase.table("concert_artists").delete().eq("concert_id", concert_id).execute()
        if clean_ids:
            rows = [
                {
                    "concert_id": concert_id,
                    "artist_id": aid,
                    "performance_time": performance_time,
                }
                for aid in clean_ids
            ]
            supabase.table("concert_artists").insert(rows).execute()
        return

    global CONCERT_ARTISTS
    CONCERT_ARTISTS = [link for link in CONCERT_ARTISTS if link["concert_id"] != concert_id]
    for aid in clean_ids:
        CONCERT_ARTISTS.append({
            "concert_artist_id": _next_id(CONCERT_ARTISTS, "concert_artist_id"),
            "concert_id": concert_id,
            "artist_id": aid,
            "performance_time": performance_time,
        })


def add_concert(festival_id, concert_name, concert_date, venue, artist_ids):
    timestamp_str = str(concert_date).replace("T", " ")
    if supabase:
        created = (
            supabase.table("concerts")
            .insert({
                "festival_id": festival_id,
                "concert_name": concert_name,
                "concert_date": timestamp_str,
                "venue": venue,
            })
            .execute()
            .data[0]
        )
        _save_concert_artists(created["concert_id"], artist_ids, timestamp_str)
        return get_concert_by_id(created["concert_id"])

    concert = {
        "concert_id": _next_id(CONCERTS, "concert_id"),
        "festival_id": festival_id,
        "concert_name": concert_name,
        "concert_date": timestamp_str,
        "venue": venue,
    }
    CONCERTS.append(concert)
    _save_concert_artists(concert["concert_id"], artist_ids, timestamp_str)
    return get_concert_by_id(concert["concert_id"])


def update_concert(concert_id, festival_id, concert_name, concert_date, venue, artist_ids):
    timestamp_str = str(concert_date).replace("T", " ")
    if supabase:
        if not get_concert_by_id(concert_id):
            return None
        supabase.table("concerts").update({
            "festival_id": festival_id,
            "concert_name": concert_name,
            "concert_date": timestamp_str,
            "venue": venue,
        }).eq("concert_id", concert_id).execute()
        _save_concert_artists(concert_id, artist_ids, timestamp_str)
        return get_concert_by_id(concert_id)

    concert = _find_by_pk(CONCERTS, "concert_id", concert_id)
    if not concert:
        return None
    concert.update({
        "festival_id": festival_id,
        "concert_name": concert_name,
        "concert_date": timestamp_str,
        "venue": venue,
    })
    _save_concert_artists(concert_id, artist_ids, timestamp_str)
    return get_concert_by_id(concert_id)


def delete_concert(concert_id):
    if supabase:
        if not get_concert_by_id(concert_id):
            return False
        supabase.table("tickets").delete().eq("concert_id", concert_id).execute()
        supabase.table("concert_artists").delete().eq("concert_id", concert_id).execute()
        supabase.table("concerts").delete().eq("concert_id", concert_id).execute()
        return True

    global CONCERTS, CONCERT_ARTISTS, TICKETS
    if not _find_by_pk(CONCERTS, "concert_id", concert_id):
        return False
    CONCERTS = [c for c in CONCERTS if c["concert_id"] != concert_id]
    CONCERT_ARTISTS = [link for link in CONCERT_ARTISTS if link["concert_id"] != concert_id]
    TICKETS = [t for t in TICKETS if t["concert_id"] != concert_id]
    return True


# ------------------------------------------------------------------
# TICKETS
# ------------------------------------------------------------------

def get_tickets():
    concerts = {c["concert_id"]: c for c in get_concerts()}

    if supabase:
        tickets_raw = supabase.table("tickets").select("*").order("ticket_id").execute().data
    else:
        tickets_raw = deepcopy(TICKETS)

    results = []
    for ticket in tickets_raw:
        item = dict(ticket)
        item["price"] = float(item["price"])
        concert = concerts.get(ticket["concert_id"])
        item["concert_name"] = concert["concert_name"] if concert else "Concert deleted"
        item["festival_name"] = concert["festival_name"] if concert else "Festival deleted"
        results.append(item)
    return results


def get_ticket_by_id(ticket_id):
    return next((t for t in get_tickets() if t["ticket_id"] == ticket_id), None)


def add_ticket(concert_id, customer_name, ticket_type, price, purchase_date):
    if supabase:
        created = (
            supabase.table("tickets")
            .insert({
                "concert_id": concert_id,
                "customer_name": customer_name,
                "ticket_type": ticket_type,
                "price": price,
                "purchase_date": str(purchase_date),
            })
            .execute()
            .data[0]
        )
        return get_ticket_by_id(created["ticket_id"])

    ticket = {
        "ticket_id": _next_id(TICKETS, "ticket_id"),
        "concert_id": concert_id,
        "customer_name": customer_name,
        "ticket_type": ticket_type,
        "price": float(price),
        "purchase_date": str(purchase_date),
    }
    TICKETS.append(ticket)
    return get_ticket_by_id(ticket["ticket_id"])


def delete_ticket(ticket_id):
    if supabase:
        if not get_ticket_by_id(ticket_id):
            return False
        supabase.table("tickets").delete().eq("ticket_id", ticket_id).execute()
        return True

    global TICKETS
    before = len(TICKETS)
    TICKETS = [t for t in TICKETS if t["ticket_id"] != ticket_id]
    return len(TICKETS) < before
