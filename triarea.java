import java.util.Scanner;

public class triarea {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String[] tall = sc.nextLine().split(" ");
        double g = Double.parseDouble(tall[0]);
        double h = Double.parseDouble(tall[1]);
        System.out.println((g * h) / 2);
        sc.close();
    }
}
