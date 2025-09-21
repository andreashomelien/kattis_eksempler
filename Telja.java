import java.util.Scanner;

public class Telja {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int tall = sc.nextInt();
        for (int i = 1; i <= tall; i++) {
            System.out.println(i);
        }
        sc.close();
    }
}

