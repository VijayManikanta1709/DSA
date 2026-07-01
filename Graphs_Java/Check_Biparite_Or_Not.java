import java.util.*;
public class Check_Biparite_Or_Not {
    static boolean isBiparite(List<List<Integer>>g,int n){
        int color[] = new int[n];
        Arrays.fill(color,-1);
    for (int i = 0;i<n;i++){
        if(color[i]==-1){
            if(dfs(g,i,0,color)==false){
                return false;
            }
        }
    }
    return true;
    }
    static boolean dfs(List<List<Integer>> g,int s , int col,int color[]){
        color[s]=col;
        for(int x : g.get(s)){
            if(color[x]==-1){
                if(dfs(g,x,1-col,color)==false){
                    return false;
                }
            }
            else if (color[x]==col){
                return false;
            }
        }
        return true;
    }
    public static void main(String args[]){
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int e = sc.nextInt();
        List<List<Integer>>g = new ArrayList<>();
        for ( int i = 0 ; i<n;i++){
            g.add(new ArrayList<>());
        }
        for(int i = 0;i<e;i++){
            int u = sc.nextInt();
            int v = sc.nextInt();

            g.get(u).add(v);
            g.get(v).add(u);
        }
        if(isBiparite(g, n)){
            System.out.println("Is Biparite..");
    }
    else{
        System.out.println("Not Biparite");
    }
    sc.close();
    }
}
