from config import getcon
from flask import Flask , request,render_template

app=Flask(__name__)

@app.route("/", methods=["GET","POST"])

def index():
    return render_template('home.html')

@app.route("/save",methods=["GET","POST"])
def savedb():
    n=request.args.get('student_name')
    e=request.args.get('email')
    m=request.args.get('phone')
    
    print(n,e,m)
    
    conn=getcon()
    cursor=conn.cursor(dictionary=True)
    
    sql="""
        SELECT
            s.student_id,
            CONCAT(s.first_name, ' ', s.last_name) AS student_name,
            s.email,
            s.phone,
            c.course_name AS department,
            c.fees,
            a.admission_status
        FROM students s
        JOIN admissions a
            ON s.student_id = a.student_id
        JOIN courses c
            ON a.course_id = c.course_id
        WHERE LOWER(TRIM(CONCAT(s.first_name, ' ' , s.last_name))) = LOWER(%s)
        AND LOWER(TRIM(email)) = LOWER(%s)
        AND s.phone = %s
            

    """
    cursor.execute(sql, (n,e,m))
    data = cursor.fetchone()
    
    cursor.close()
    conn.close()
    
    if data:
        return render_template('home.html', result=data)
    else:
        return render_template(
            'home.html',
            error="student details not found "
        )
        
        
    
    
if __name__ == '__main__':
    app.run(debug=True)
    