# =========================================================
# UNIT TESTS FOR student_teacher_graph.py
# =========================================================

import pytest

from student_teacher_graph import (
    get_connection,
    create_schema,
    insert_students,
    insert_teachers,
    insert_courses,
    insert_departments,
    create_relationships,
    run_queries
)

# =========================================================
# get_connection()
# =========================================================

def test_get_connection():
    print("\n🧪 get_connection()")

    try:
        conn = get_connection()

        assert conn is not None

        print("✅ PASSED")

    except Exception as e:
        pytest.fail(f"❌ FAILED: {e}", pytrace=False)


# =========================================================
# create_schema()
# =========================================================

def test_create_schema():
    print("\n🧪 create_schema()")

    try:
        conn = get_connection()

        create_schema(conn)

        print("✅ PASSED")

    except Exception as e:
        pytest.fail(f"❌ FAILED: {e}", pytrace=False)


# =========================================================
# insert_students()
# =========================================================

def test_insert_students():
    print("\n🧪 insert_students()")

    try:
        conn = get_connection()

        create_schema(conn)
        insert_students(conn)

        result = conn.execute("""
        MATCH (s:Student)
        RETURN COUNT(s)
        """)

        count = result.get_next()[0]

        assert count > 0

        print("✅ PASSED")

    except Exception as e:
        pytest.fail(f"❌ FAILED: {e}", pytrace=False)


# =========================================================
# insert_teachers()
# =========================================================

def test_insert_teachers():

    try:
        conn = get_connection()

        create_schema(conn)
        insert_teachers(conn)

        result = conn.execute("""
        MATCH (t:Teacher)
        RETURN COUNT(t)
        """)

        count = result.get_next()[0]

        assert count > 0

        print("✅ PASSED")

    except Exception as e:
        pytest.fail(f"❌ FAILED: {e}", pytrace=False)


# =========================================================
# insert_courses()
# =========================================================

def test_insert_courses():

    try:
        conn = get_connection()

        create_schema(conn)
        insert_courses(conn)

        result = conn.execute("""
        MATCH (c:Course)
        RETURN COUNT(c)
        """)

        count = result.get_next()[0]

        assert count > 0

        print("✅ PASSED")

    except Exception as e:
        pytest.fail(f"❌ FAILED: {e}", pytrace=False)


# =========================================================
# insert_departments()
# =========================================================

def test_insert_departments():

    try:
        conn = get_connection()

        create_schema(conn)
        insert_departments(conn)

        result = conn.execute("""
        MATCH (d:Department)
        RETURN COUNT(d)
        """)

        count = result.get_next()[0]

        assert count > 0

        print("✅ PASSED")

    except Exception as e:
        pytest.fail(f"❌ FAILED: {e}", pytrace=False)


# =========================================================
# create_relationships()
# =========================================================

def test_create_relationships():

    try:
        conn = get_connection()

        create_schema(conn)

        insert_students(conn)
        insert_teachers(conn)
        insert_courses(conn)
        insert_departments(conn)

        create_relationships(conn)

        result = conn.execute("""
        MATCH (s:Student)-[:TAUGHT_BY]->(t:Teacher)
        RETURN COUNT(*)
        """)

        count = result.get_next()[0]

        assert count > 0

        print("✅ PASSED")

    except Exception as e:
        pytest.fail(f"❌ FAILED: {e}", pytrace=False)


# =========================================================
# run_queries()
# =========================================================

def test_run_queries():

    try:
        conn = get_connection()

        create_schema(conn)

        insert_students(conn)
        insert_teachers(conn)
        insert_courses(conn)
        insert_departments(conn)

        create_relationships(conn)

        run_queries(conn)

        print("✅ PASSED")

    except Exception as e:
        pytest.fail(f"❌ FAILED: {e}", pytrace=False)


# =========================================================
# COMPLETE GRAPH TEST
# =========================================================

def test_complete_graph_pipeline():

    try:
        conn = get_connection()

        create_schema(conn)

        insert_students(conn)
        insert_teachers(conn)
        insert_courses(conn)
        insert_departments(conn)

        create_relationships(conn)

        result = conn.execute("""
        MATCH (s:Student)-[:TAUGHT_BY]->(t:Teacher)
        RETURN s.name,t.name
        """)

        assert result.has_next()

        print("✅ COMPLETE GRAPH PIPELINE PASSED")

    except Exception as e:
        pytest.fail(f"❌ FAILED: {e}", pytrace=False)