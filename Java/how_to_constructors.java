class student{
    String name;
    int reg_no;
    double cgpa;
    boolean isEnrolled;

    student(String nm,int rn,double gpa){
        this.name = nm;
        this.reg_no = rn;
        this.cgpa = gpa;
        this.isEnrolled = true;
    }

    void study(){
        System.out.println(this.name+" is studying ...");
    }
}





public class how_to_constructors {
    public static void main(String[] args){
        student s1 = new student("jhon", 4345, 8.9);
        student s2 = new student("Ray", 2345, 9.9);
        
        System.out.println(s1.name);
        System.out.println(s2.name);
        s1.study();
        s2.study();


    }
}
