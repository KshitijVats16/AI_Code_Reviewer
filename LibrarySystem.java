import java.io.*;
import java.util.*;

public class LibrarySystem {
    public ArrayList<String> bks = new ArrayList<>();

    public void readFile(String p) {
        try {
            FileReader r = new FileReader(p);
            int d = r.read();
            while(d != -1) {
                System.out.print((char)d);
                d = r.read();
            }
        } catch (Exception e) {
            
        }
    }

    public void add(String s) {
        
        bks.add(s);
    }
}