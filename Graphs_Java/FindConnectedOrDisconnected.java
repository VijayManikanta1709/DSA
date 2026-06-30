import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Scanner;

public class FindConnectedOrDisconnected {
    HashMap<Integer,List<Integer>>hm;
    List<Integer>l;
    int n;
    FindConnectedOrDisconnected(int n){
        this.n=n;
        hm=new HashMap<>();
        for(int i=0;i<n;i++){
        hm.put(i,new ArrayList<>());
        }
    }
    public void addEdge(int u,int v){
        hm.get(u).add(v);
    }
    public void display(){
        for(int i:hm.keySet()){
            System.out.print(i+"-"+hm.get(i));
            System.out.println();
        }
    }
    public void dfs1(int s,boolean visited[],List<Integer>res){
        res.add(s);
        visited[s]=true;
        for(int i:hm.get(s)){
            if(!visited[i]){
                dfs1(i,visited,res);
            }
        }
    }
    public int dfs(int s){
        boolean visited[] = new boolean[n];
        List<Integer>res=new ArrayList<>();
        dfs1(s, visited, res);
        int c = 0;
        for (int i = 0; i<n;i++){
            if(!visited[i]){
                c++;
                dfs1(i,visited,res);
            }
        }

        return c;
    }
    public static void main(String args[]){
        Scanner sc=new Scanner(System.in);
        int n=sc.nextInt();
        FindConnectedOrDisconnected g=new FindConnectedOrDisconnected(n);
        while(true){
            int u=sc.nextInt();
            int v=sc.nextInt();
            g.addEdge(u, v);
            System.out.print("Enter -1 to exit:");
            int x=sc.nextInt();
            if(x==-1){
                break;
            }
        }
        System.out.println("Enter Start Vertex");
        int start = sc.nextInt();
        int ans = g.dfs(start);
        if (ans==0){
            System.out.println("Connected");
        }
        else{
            System.out.println("Disconnected");
        }
        sc.close();
    }
}

