import java.util.Scanner;
public class Assignment_1_2 {
    public static void main(String[] args){
        Scanner scan = new Scanner(System.in);
        System.out.println("Give a number");
        int n = scan.nextInt();
        for (int i = 2; i <= n ; i++){
                if (n%i == 0 ){
                    System.out.println("This is not a prime number");
                    break;
                    }   
                System.out.println(n+ " is a prime number");
                break;
            }

        }
    }



