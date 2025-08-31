class Student{
    String name;
    String reg_no;
    String Branch;
    double cgpa;
    boolean isDayscholar;

    Student(String name,String reg_no,String Branch,double cgpa,boolean isDayscholar){
        this.name = name;
        this.reg_no = reg_no;
        this.Branch = Branch;
        this.cgpa = cgpa;
        this.isDayscholar = isDayscholar;
    }

    Student(String name,String reg_no){
        this.name = name;
        this.reg_no = reg_no;
        this.Branch = "Not Provided";
        this.cgpa = 0;
        this.isDayscholar = true;
    }

    Student(){
        this.name = "Not provided";
        this.reg_no = "00AAA0000";
        this.Branch = "Not provided";
        this.cgpa = 0;
        this.isDayscholar = true;
    }

    void display(){
        System.out.println(this.name+"\t"+this.reg_no+"\t"+this.Branch+"\t"+this.cgpa+"\t"+this.isDayscholar);
    }
}

public class Assignment_1 {

    public static void main(String[] args){
        Student s1 = new Student("Vikram","24MIC7832","M.tech computer science",9.2,true);
        Student s2 = new Student("Phuspa","22BCE8423");
        Student s3 = new Student();

        s1.display();
        s2.display();
        s3.display();
    }
}