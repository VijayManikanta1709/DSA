import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;
import java.util.Stack;

public class TopologicalSort_Using_DFS {
    public static List<Integer> topoSort(List<List<Integer>>g,int n){
        boolean visited[] = new boolean[n];
        Stack<Integer>st=new Stack<>();
        for(int i = 0 ; i < n ; i++){
            if(!visited[i]){
                dfs(i,visited,g,st);
            }
        }
        List<Integer>res=new ArrayList<>();
        while(!st.empty()){
            res.add(st.pop());
        }
        return res;
    }
    static void dfs(int s,boolean visited [],List<List<Integer>>g,Stack<Integer>st){
        visited[s]=true;
        for(int x : g.get(s)){
            if(!visited[x]){
                dfs(x,visited,g,st);
            }
        }
        st.push(s);
    }
    public static void main(String[] args) {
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
        }
        List<Integer>res= topoSort(g,n);
        for(int x : res){
            System.out.println(x+" ");
        }
        sc.close();
    }
}