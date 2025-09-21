import java.util.Scanner;

public class addingtrouble {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String[] tall = sc.nextLine().split(" ");
        int a = Integer.parseInt(tall[0]);
        int b = Integer.parseInt(tall[1]);
        int c = Integer.parseInt(tall[2]);

        if ((a + b) == c) {
            System.out.println("correct!");
        } else {
            System.out.println("wrong!");
        }

        sc.close();
    }
}
