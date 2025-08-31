// overloaded constructors == allowss a class to have multiple constructors with different parameters lists 
// Enabling objects to be initialized in various ways
class users{
    String username;
    String email;
    int age;
    
    users(){
        this.username = "guest";
        this.email = "Not provided";
        this.age = 0;
    }
    users(String username){
        this.username = username;
        this.email = "Not provided";
        this.age = 0;
    }
    users(String username,String email){
        this.username = username;
        this.email = email;
        this.age = 0;
    }
    users(String username,String email,int age){
        this.username = username;
        this.email = email;
        this.age = age;
    }

}


public class how_to_overloadConstructors {
    public static void main(String[] args){
        users u1 = new users("hanzo");
        users u2 = new users("shikamaru","shikamarunara5@gmail.com");
        users u3 = new users("Naruto","narutouzumaki19@gmail.com",17);

        System.out.println(u1.username);
        System.out.println(u1.email);
        System.out.println(u1.age);
        System.out.println(u2.username);
        System.out.println(u2.email);
        System.out.println(u2.age);
        System.out.println(u3.username);
        System.out.println(u3.email);
        System.out.println(u3.age);
    }
}
