import java.util.Scanner;

public class equalshots {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String[] alleLinjer = sc.nextLine().split(" ");
        int antLinjerA = Integer.parseInt(alleLinjer[0]);
        int antLinjerB = Integer.parseInt(alleLinjer[1]);

        int sumAlkoA = 0;
        for (int i = 0; i < antLinjerA; i++) {
            String[] alkoA = sc.nextLine().split(" ");
            sumAlkoA += Integer.parseInt(alkoA[1]);
        }

        int sumAlkoB = 0;
        for (int i = 0; i < antLinjerB; i++) {
            String[] alkoB = sc.nextLine().split(" ");
            sumAlkoB += Integer.parseInt(alkoB[1]);
        }

        if ((sumAlkoA / antLinjerA) == (sumAlkoB / antLinjerB)) {
            System.out.println("same");
        } else {
            System.out.println("different");
        }

        sc.close();
    }
}
