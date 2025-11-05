import psycopg #Psycopg 3
from tabulate import tabulate

# retrieves and displays all records from the students table
def getAllStudents(cursor):
    # retrieves records
    cursor.execute("SELECT * FROM students")
    record_list = cursor.fetchall()

    # display table
    headers = ["student_id","first_name","last_name","email","enrollment_date"]
    print(tabulate(record_list, headers=headers, tablefmt="psql"), '\n')

# inserts a new student record into the students table
def addStudent(cursor, first_name, last_name, email, enrollment_date):
    cursor.execute("INSERT INTO students (first_name, last_name, email, enrollment_date) VALUES (%s, %s, %s, %s)",
                   (first_name, last_name, email, enrollment_date))

# updates the email address for a student with the specified student_id
def updateStudentEmail(cursor, student_id, new_email):
    cursor.execute("UPDATE students SET email=%s WHERE student_id=%s",
                   (new_email, student_id))

# deletes the record of the student with the specified student_id
def deleteStudent(cursor, student_id):
    cursor.execute("DELETE FROM students WHERE student_id=%s", (student_id,))


def main():
    # Connect to an existing database
    with psycopg.connect(host="localhost", port=5433, dbname="a3", password="postgres", user="postgres") as conn:

        # Open a cursor to perform database operations
        with conn.cursor() as cur:

            getAllStudents(cur)

            # addStudent(cur, 'Cora', 'Xie', 'unknown', '2022-12-22')
            # getAllStudents(cur)

            # updateStudentEmail(cur, 4, 'coraxie@cmail.carleton.ca')
            # getAllStudents(cur)

            # deleteStudent(cur, 4)
            # getAllStudents(cur)

            # Make the changes to the database persistent
            conn.commit()

if __name__ == "__main__":
    main()