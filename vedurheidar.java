import java.util.ArrayList;
import java.util.Scanner;

public class vedurheidar {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int vindHastighet = Integer.parseInt(sc.nextLine());
        int antVeier = Integer.parseInt(sc.nextLine());

        ArrayList<ArrayList<String>> result = new ArrayList<>();

        for (int i = 0; i < antVeier; i++) {
            String[] tempVei = sc.nextLine().split(" ");
            String veiNavn = tempVei[0];
            int veiVind = Integer.parseInt(tempVei[1]);

            String status = "lokud";
            if (veiVind >= vindHastighet) {
                status = "opin";
            }
            ArrayList<String> temp = new ArrayList<>();
            temp.add(veiNavn);
            temp.add(status);
            result.add(temp);
        }
        sc.close();

        for (ArrayList<String> vei : result) {
            System.out.println(vei.get(0) + " " + vei.get(1));
        }
    }
}
