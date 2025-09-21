import java.util.ArrayList;
import java.util.Scanner;

public class knotknowledge {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int antLinjer = Integer.parseInt(sc.nextLine());
        String[] maLare = sc.nextLine().split(" ");
        ArrayList<Integer> maLareListe = new ArrayList<>();
        for (int i = 0; i < antLinjer; i++) {
            maLareListe.add(Integer.parseInt(maLare[i]));
        }

        String[] lart = sc.nextLine().split(" ");
        ArrayList<Integer> lartListe = new ArrayList<>();
        for (int i = 0; i < antLinjer - 1; i++) {
            lartListe.add(Integer.parseInt(lart[i]));
        }

        for (int tall : maLareListe) {
            if (!lartListe.contains(tall)) {
                System.out.println(tall);
            }
        }

        sc.close();
    }
}
