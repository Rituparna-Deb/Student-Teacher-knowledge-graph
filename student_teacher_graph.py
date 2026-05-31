# =========================================================
# STUDENT TEACHER KNOWLEDGE GRAPH USING KUZUDB
# =========================================================

import kuzu

DB_PATH = "student_teacher_db"

# =========================================================
# CONNECTION
# =========================================================

def get_connection():

    db = kuzu.Database(DB_PATH)
    conn = kuzu.Connection(db)

    return conn


# =========================================================
# CREATE SCHEMA
# =========================================================

def create_schema(conn):

    # Student Node

    try:
        conn.execute("""
        CREATE NODE TABLE Student(
            student_id STRING,
            name STRING,
            age INT64,
            PRIMARY KEY(student_id)
        )
        """)
    except:
        pass

    # Teacher Node

    try:
        conn.execute("""
        CREATE NODE TABLE Teacher(
            teacher_id STRING,
            name STRING,
            subject STRING,
            PRIMARY KEY(teacher_id)
        )
        """)
    except:
        pass

    # Course Node

    try:
        conn.execute("""
        CREATE NODE TABLE Course(
            course_id STRING,
            course_name STRING,
            PRIMARY KEY(course_id)
        )
        """)
    except:
        pass

    # Department Node

    try:
        conn.execute("""
        CREATE NODE TABLE Department(
            dept_id STRING,
            dept_name STRING,
            PRIMARY KEY(dept_id)
        )
        """)
    except:
        pass

    # Relationships

    try:
        conn.execute("""
        CREATE REL TABLE TAUGHT_BY(
            FROM Student TO Teacher
        )
        """)
    except:
        pass

    try:
        conn.execute("""
        CREATE REL TABLE ENROLLED_IN(
            FROM Student TO Course
        )
        """)
    except:
        pass

    try:
        conn.execute("""
        CREATE REL TABLE TEACHES(
            FROM Teacher TO Course
        )
        """)
    except:
        pass

    try:
        conn.execute("""
        CREATE REL TABLE BELONGS_TO(
            FROM Teacher TO Department
        )
        """)
    except:
        pass

    print("Schema Created Successfully")


# =========================================================
# INSERT STUDENTS
# =========================================================

def insert_students(conn):

    students = [

        ("S101", "Rahul", 20),
        ("S102", "Priya", 21),
        ("S103", "Aman", 19)

    ]

    for sid, name, age in students:

        conn.execute(f"""
        MERGE (s:Student {{
            student_id:'{sid}',
            name:'{name}',
            age:{age}
        }})
        """)

    print("Students Inserted")


# =========================================================
# INSERT TEACHERS
# =========================================================

def insert_teachers(conn):

    teachers = [

        ("T201", "Dr Sharma", "Database"),
        ("T202", "Dr Singh", "AI")

    ]

    for tid, name, subject in teachers:

        conn.execute(f"""
        MERGE (t:Teacher {{
            teacher_id:'{tid}',
            name:'{name}',
            subject:'{subject}'
        }})
        """)

    print("Teachers Inserted")


# =========================================================
# INSERT COURSES
# =========================================================

def insert_courses(conn):

    courses = [

        ("C301", "Database Management"),
        ("C302", "Artificial Intelligence")

    ]

    for cid, cname in courses:

        conn.execute(f"""
        MERGE (c:Course {{
            course_id:'{cid}',
            course_name:'{cname}'
        }})
        """)

    print("Courses Inserted")


# =========================================================
# INSERT DEPARTMENTS
# =========================================================

def insert_departments(conn):

    departments = [

        ("D01", "Computer Science"),
        ("D02", "Information Technology")

    ]

    for did, dname in departments:

        conn.execute(f"""
        MERGE (d:Department {{
            dept_id:'{did}',
            dept_name:'{dname}'
        }})
        """)

    print("Departments Inserted")


# =========================================================
# CREATE RELATIONSHIPS
# =========================================================

def create_relationships(conn):

    # Rahul -> Dr Sharma

    conn.execute("""
    MATCH (s:Student), (t:Teacher)
    WHERE s.student_id='S101'
    AND t.teacher_id='T201'
    MERGE (s)-[:TAUGHT_BY]->(t)
    """)

    # Priya -> Dr Singh

    conn.execute("""
    MATCH (s:Student), (t:Teacher)
    WHERE s.student_id='S102'
    AND t.teacher_id='T202'
    MERGE (s)-[:TAUGHT_BY]->(t)
    """)

    # Student -> Course

    conn.execute("""
    MATCH (s:Student), (c:Course)
    WHERE s.student_id='S101'
    AND c.course_id='C301'
    MERGE (s)-[:ENROLLED_IN]->(c)
    """)

    conn.execute("""
    MATCH (s:Student), (c:Course)
    WHERE s.student_id='S102'
    AND c.course_id='C302'
    MERGE (s)-[:ENROLLED_IN]->(c)
    """)

    # Teacher -> Course

    conn.execute("""
    MATCH (t:Teacher), (c:Course)
    WHERE t.teacher_id='T201'
    AND c.course_id='C301'
    MERGE (t)-[:TEACHES]->(c)
    """)

    conn.execute("""
    MATCH (t:Teacher), (c:Course)
    WHERE t.teacher_id='T202'
    AND c.course_id='C302'
    MERGE (t)-[:TEACHES]->(c)
    """)

    # Teacher -> Department

    conn.execute("""
    MATCH (t:Teacher), (d:Department)
    WHERE t.teacher_id='T201'
    AND d.dept_id='D01'
    MERGE (t)-[:BELONGS_TO]->(d)
    """)

    conn.execute("""
    MATCH (t:Teacher), (d:Department)
    WHERE t.teacher_id='T202'
    AND d.dept_id='D02'
    MERGE (t)-[:BELONGS_TO]->(d)
    """)

    print("Relationships Created")


# =========================================================
# SAMPLE QUERIES
# =========================================================

def run_queries(conn):

    print("\nStudents and Their Teachers\n")

    result = conn.execute("""
    MATCH (s:Student)-[:TAUGHT_BY]->(t:Teacher)
    RETURN s.name, t.name
    """)

    while result.has_next():
        print(result.get_next())


# =========================================================
# MAIN
# =========================================================

def main():

    conn = get_connection()

    create_schema(conn)

    insert_students(conn)

    insert_teachers(conn)

    insert_courses(conn)

    insert_departments(conn)

    create_relationships(conn)

    run_queries(conn)

    print("\nStudent-Teacher Graph Created Successfully")


if __name__ == "__main__":
    main()