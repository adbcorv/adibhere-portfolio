
import os
import sqlite3
from functools import wraps

from flask import (
    Flask, render_template, request,
    redirect, url_for, session, flash
)
from werkzeug.utils import secure_filename


# ==========================================
# KONFIGURASI
# ==========================================

app = Flask(__name__)

# Secret key dari environment variable
app.secret_key = os.environ.get("SECRET_KEY") or os.urandom(32)

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

DATABASE = os.path.join(BASE_DIR, "database.db")

UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}

# Admin credentials dari environment variable
ADMIN_USERNAME = os.environ.get("ADMIN_USERNAME", "admin")

ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "admin123")

# ==========================================
# DATABASE
# ==========================================

def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS profile (
            id INTEGER PRIMARY KEY,
            name TEXT,
            title TEXT,
            role TEXT,
            bio TEXT,
            description TEXT,
            email TEXT,
            instagram TEXT,
            location TEXT,
            photo TEXT,
            about_photo TEXT
        )
    """)

    # Tambahkan kolom about_photo jika database lama belum memilikinya.
    profile_columns = [
        row["name"] for row in cursor.execute("PRAGMA table_info(profile)").fetchall()
    ]
    if "about_photo" not in profile_columns:
        cursor.execute("ALTER TABLE profile ADD COLUMN about_photo TEXT DEFAULT ''")

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            number TEXT,
            title TEXT NOT NULL,
            category TEXT,
            description TEXT,
            image TEXT,
            year TEXT,
            link TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS skills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            level TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS experiences (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            year TEXT,
            period TEXT,
            title TEXT NOT NULL,
            position TEXT,
            organization TEXT,
            company TEXT,
            description TEXT
        )
    """)

    # Data profil awal
    cursor.execute("SELECT COUNT(*) FROM profile")
    if cursor.fetchone()[0] == 0:
        cursor.execute("""
            INSERT INTO profile (
                id, name, title, role, bio, description,
                email, instagram, location, photo, about_photo
            )
            VALUES (1, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            "ADIB",
            "CREATIVE DEVELOPER",
            "CREATIVE DEVELOPER",
            "Creating digital experiences through design, code, and creative experiments.",
            "Creating digital experiences through design, code, and creative experiments.",
            "yourmail@example.com",
            "https://instagram.com/",
            "Yogyakarta, Indonesia",
            "",
            ""
        ))

    # Data project awal
    cursor.execute("SELECT COUNT(*) FROM projects")
    if cursor.fetchone()[0] == 0:
        initial_projects = [
            ("01", "Vadelu Catalog", "WEB DESIGN",
             "Fashion catalog website.", "project-1.jpg", "2026", ""),
            ("02", "Portfolio Website", "WEB DEVELOPMENT",
             "Personal portfolio website.", "project-2.jpg", "2026", ""),
            ("03", "Creative Poster", "GRAPHIC DESIGN",
             "Experimental visual design.", "project-3.jpg", "2026", "")
        ]

        cursor.executemany("""
            INSERT INTO projects
            (number, title, category, description, image, year, link)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, initial_projects)

    # Data skills awal
    cursor.execute("SELECT COUNT(*) FROM skills")
    if cursor.fetchone()[0] == 0:
        initial_skills = [
            ("HTML & CSS", "INTERMEDIATE"),
            ("JavaScript", "LEARNING"),
            ("Python", "LEARNING"),
            ("Flask", "LEARNING"),
            ("Figma", "INTERMEDIATE"),
            ("Photoshop", "INTERMEDIATE"),
            ("CorelDRAW", "INTERMEDIATE"),
            ("Blender", "LEARNING")
        ]

        cursor.executemany("""
            INSERT INTO skills (name, level)
            VALUES (?, ?)
        """, initial_skills)

    # Data experience awal
    cursor.execute("SELECT COUNT(*) FROM experiences")
    if cursor.fetchone()[0] == 0:
        cursor.execute("""
            INSERT INTO experiences (
                year, period, title, position,
                organization, company, description
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            "2026",
            "2026",
            "Creative Projects",
            "Creative Projects",
            "Personal Project",
            "Personal Project",
            "Developing creative and digital projects."
        ))

    db.commit()
    db.close()


# ==========================================
# HELPER
# ==========================================

def login_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if not session.get("admin_logged_in"):
            flash("Login terlebih dahulu.", "error")
            return redirect(url_for("login"))

        return function(*args, **kwargs)

    return wrapper


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


def save_image(file):
    if file and file.filename and allowed_file(file.filename):
        filename = secure_filename(file.filename)

        # Hindari nama file yang sama menimpa file sebelumnya
        name, extension = os.path.splitext(filename)
        filename = f"{name}_{os.urandom(4).hex()}{extension}"

        file.save(os.path.join(UPLOAD_FOLDER, filename))
        return filename

    return None


def get_profile():
    db = get_db()
    profile_data = db.execute(
        "SELECT * FROM profile WHERE id = 1"
    ).fetchone()
    db.close()

    return dict(profile_data) if profile_data else {}


def get_public_data():
    db = get_db()

    projects_data = db.execute(
        "SELECT * FROM projects ORDER BY id DESC"
    ).fetchall()

    skills_data = db.execute(
        "SELECT * FROM skills ORDER BY id ASC"
    ).fetchall()

    experiences_data = db.execute(
        "SELECT * FROM experiences ORDER BY id DESC"
    ).fetchall()

    db.close()

    return (
        [dict(item) for item in projects_data],
        [dict(item) for item in skills_data],
        [dict(item) for item in experiences_data]
    )


# ==========================================
# PUBLIC WEBSITE
# ==========================================

@app.route("/")
def home():
    profile = get_profile()
    projects, skills, experiences = get_public_data()

    return render_template(
        "index.html",
        profile=profile,
        projects=projects,
        skills=skills,
        experiences=experiences
    )


# ==========================================
# LOGIN
# ==========================================

@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get("admin_logged_in"):
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session["admin_logged_in"] = True
            session["admin_username"] = username

            flash("Welcome back, Admin!", "success")
            return redirect(url_for("dashboard"))

        flash("Username atau password salah!", "error")

    return render_template("auth/login.html")


# ==========================================
# DASHBOARD
# ==========================================

@app.route("/admin")
@login_required
def dashboard():
    db = get_db()

    total_projects = db.execute(
        "SELECT COUNT(*) FROM projects"
    ).fetchone()[0]

    total_skills = db.execute(
        "SELECT COUNT(*) FROM skills"
    ).fetchone()[0]

    total_experiences = db.execute(
        "SELECT COUNT(*) FROM experiences"
    ).fetchone()[0]

    db.close()

    return render_template(
        "admin/dashboard.html",
        total_projects=total_projects,
        total_skills=total_skills,
        total_experiences=total_experiences,
        profile=get_profile()
    )


# ==========================================
# PROJECTS - READ
# ==========================================

@app.route("/admin/projects")
@login_required
def projects():
    db = get_db()
    data = db.execute(
        "SELECT * FROM projects ORDER BY id DESC"
    ).fetchall()
    db.close()

    return render_template(
        "admin/projects.html",
        projects=data
    )


# ==========================================
# PROJECTS - CREATE
# ==========================================

@app.route("/admin/projects/add", methods=["GET", "POST"])
@login_required
def project_add():
    if request.method == "POST":
        title = request.form.get("title", "").strip()

        if not title:
            flash("Nama project wajib diisi.", "error")
            return redirect(url_for("project_add"))

        image = save_image(request.files.get("image"))

        db = get_db()
        db.execute("""
            INSERT INTO projects
            (number, title, category, description, image, year, link)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            request.form.get("number", "").strip(),
            title,
            request.form.get("category", "").strip(),
            request.form.get("description", "").strip(),
            image or "",
            request.form.get("year", "").strip(),
            request.form.get("link", "").strip()
        ))
        db.commit()
        db.close()

        flash("Project berhasil ditambahkan.", "success")
        return redirect(url_for("projects"))

    return render_template("admin/project_form.html", project=None)


# ==========================================
# PROJECTS - UPDATE
# ==========================================

@app.route("/admin/projects/edit/<int:id>", methods=["GET", "POST"])
@login_required
def project_edit(id):
    db = get_db()
    project = db.execute(
        "SELECT * FROM projects WHERE id = ?", (id,)
    ).fetchone()

    if not project:
        db.close()
        flash("Project tidak ditemukan.", "error")
        return redirect(url_for("projects"))

    if request.method == "POST":
        title = request.form.get("title", "").strip()

        if not title:
            db.close()
            flash("Nama project wajib diisi.", "error")
            return redirect(url_for("project_edit", id=id))

        image = save_image(request.files.get("image"))
        image_name = image if image else project["image"]

        db.execute("""
            UPDATE projects SET
                number = ?, title = ?, category = ?,
                description = ?, image = ?, year = ?, link = ?
            WHERE id = ?
        """, (
            request.form.get("number", "").strip(),
            title,
            request.form.get("category", "").strip(),
            request.form.get("description", "").strip(),
            image_name,
            request.form.get("year", "").strip(),
            request.form.get("link", "").strip(),
            id
        ))

        db.commit()
        db.close()

        flash("Project berhasil diperbarui.", "success")
        return redirect(url_for("projects"))

    project_data = dict(project)
    db.close()

    return render_template(
        "admin/project_form.html",
        project=project_data
    )


# ==========================================
# PROJECTS - DELETE
# ==========================================

@app.route("/admin/projects/delete/<int:id>", methods=["POST"])
@login_required
def project_delete(id):
    db = get_db()
    db.execute("DELETE FROM projects WHERE id = ?", (id,))
    db.commit()
    db.close()

    flash("Project berhasil dihapus.", "success")
    return redirect(url_for("projects"))


# ==========================================
# SKILLS - READ
# ==========================================

@app.route("/admin/skills")
@login_required
def skills():
    db = get_db()
    data = db.execute(
        "SELECT * FROM skills ORDER BY id ASC"
    ).fetchall()
    db.close()

    return render_template("admin/skills.html", skills=data)


# ==========================================
# SKILLS - CREATE
# ==========================================

@app.route("/admin/skills/add", methods=["POST"])
@login_required
def skill_add():
    name = request.form.get("name", "").strip()
    level = request.form.get("level", "").strip()

    if not name:
        flash("Nama skill wajib diisi.", "error")
        return redirect(url_for("skills"))

    db = get_db()
    db.execute(
        "INSERT INTO skills (name, level) VALUES (?, ?)",
        (name, level)
    )
    db.commit()
    db.close()

    flash("Skill berhasil ditambahkan.", "success")
    return redirect(url_for("skills"))


# ==========================================
# SKILLS - UPDATE
# ==========================================

@app.route("/admin/skills/edit/<int:id>", methods=["POST"])
@login_required
def skill_edit(id):
    name = request.form.get("name", "").strip()
    level = request.form.get("level", "").strip()

    if not name:
        flash("Nama skill wajib diisi.", "error")
        return redirect(url_for("skills"))

    db = get_db()
    db.execute("""
        UPDATE skills SET name = ?, level = ?
        WHERE id = ?
    """, (name, level, id))
    db.commit()
    db.close()

    flash("Skill berhasil diperbarui.", "success")
    return redirect(url_for("skills"))


# ==========================================
# SKILLS - DELETE
# ==========================================

@app.route("/admin/skills/delete/<int:id>", methods=["POST"])
@login_required
def skill_delete(id):
    db = get_db()
    db.execute("DELETE FROM skills WHERE id = ?", (id,))
    db.commit()
    db.close()

    flash("Skill berhasil dihapus.", "success")
    return redirect(url_for("skills"))


# ==========================================
# EXPERIENCES - READ
# ==========================================

@app.route("/admin/experiences")
@login_required
def experiences():
    db = get_db()
    data = db.execute(
        "SELECT * FROM experiences ORDER BY id DESC"
    ).fetchall()
    db.close()

    return render_template(
        "admin/experiences.html",
        experiences=data
    )


# ==========================================
# EXPERIENCES - CREATE
# ==========================================

@app.route("/admin/experiences/add", methods=["POST"])
@login_required
def experience_add():
    title = request.form.get("title", "").strip()

    if not title:
        flash("Nama pengalaman wajib diisi.", "error")
        return redirect(url_for("experiences"))

    year = request.form.get("year", "").strip()
    organization = request.form.get("organization", "").strip()
    description = request.form.get("description", "").strip()

    db = get_db()
    db.execute("""
        INSERT INTO experiences (
            year, period, title, position,
            organization, company, description
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        year, year, title, title,
        organization, organization, description
    ))
    db.commit()
    db.close()

    flash("Experience berhasil ditambahkan.", "success")
    return redirect(url_for("experiences"))


# ==========================================
# EXPERIENCES - UPDATE
# ==========================================

@app.route("/admin/experiences/edit/<int:id>", methods=["POST"])
@login_required
def experience_edit(id):
    title = request.form.get("title", "").strip()

    if not title:
        flash("Nama pengalaman wajib diisi.", "error")
        return redirect(url_for("experiences"))

    year = request.form.get("year", "").strip()
    organization = request.form.get("organization", "").strip()
    description = request.form.get("description", "").strip()

    db = get_db()
    db.execute("""
        UPDATE experiences SET
            year = ?, period = ?, title = ?, position = ?,
            organization = ?, company = ?, description = ?
        WHERE id = ?
    """, (
        year, year, title, title,
        organization, organization, description, id
    ))
    db.commit()
    db.close()

    flash("Experience berhasil diperbarui.", "success")
    return redirect(url_for("experiences"))


# ==========================================
# EXPERIENCES - DELETE
# ==========================================

@app.route("/admin/experiences/delete/<int:id>", methods=["POST"])
@login_required
def experience_delete(id):
    db = get_db()
    db.execute("DELETE FROM experiences WHERE id = ?", (id,))
    db.commit()
    db.close()

    flash("Experience berhasil dihapus.", "success")
    return redirect(url_for("experiences"))


# ==========================================
# PROFILE - UPDATE
# ==========================================

@app.route("/admin/profile", methods=["GET", "POST"])
@login_required
def profile_edit():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        email = request.form.get("email", "").strip()
        instagram = request.form.get("instagram", "").strip()
        location = request.form.get("location", "").strip()

        if not name:
            flash("Nama profil wajib diisi.", "error")
            return redirect(url_for("profile_edit"))

        current_profile = get_profile()
        # Foto Hero dan foto About disimpan secara terpisah.
        image = save_image(request.files.get("photo"))
        about_image = save_image(request.files.get("about_photo"))

        photo = image if image else current_profile.get("photo", "")
        about_photo = (
            about_image
            if about_image
            else current_profile.get("about_photo", "")
        )

        db = get_db()
        db.execute("""
            UPDATE profile SET
                name = ?, title = ?, role = ?,
                bio = ?, description = ?, email = ?,
                instagram = ?, location = ?,
                photo = ?, about_photo = ?
            WHERE id = 1
        """, (
            name, title, title,
            description, description, email,
            instagram, location, photo, about_photo
        ))
        db.commit()
        db.close()

        flash("Profil berhasil diperbarui.", "success")
        return redirect(url_for("profile_edit"))

    return render_template(
        "admin/profile.html",
        profile=get_profile()
    )


# ==========================================
# LOGOUT
# ==========================================

@app.route("/logout")
@login_required
def logout():
    session.clear()
    flash("Berhasil logout.", "success")
    return redirect(url_for("home"))


# ==========================================
# JALANKAN APLIKASI
# ==========================================

init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
