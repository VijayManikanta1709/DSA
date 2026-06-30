import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;
import java.util.Stack;
public class DFSIteration{
    int M[][],n;
    DFSIteration(int n){
        this.n=n;
        M=new int [n][n];
    }
    public void addEdge(int u,int v){
        M[u][v]=1;
        M[v][u]=1;
    }
    public void display(){
        for(int r[]: M){
            for (int x:r){
                System.out.print(x+" ");
            }
            System.out.println();
        }
    }
    public List<Integer> dfs(int s,boolean visited[]){
        Stack<Integer>st=new Stack<>();
        st.push(s);
        visited[s]=true;
        List<Integer>res = new ArrayList<>();
        while(!st.isEmpty()){
            int curr=st.pop();
            res.add(curr);
            for (int i = 0 ; i < n ; i++){
                if(M[curr][i]==1&&!visited[i]){
                    st.push(i);
                    visited[i]=true;
                }
            }
        }
         return res;
    }
    public static void main(String args[]){
        Scanner sc = new Scanner(System.in);
        System.out.println(" Enter no.of vertices");
        int n = sc.nextInt();
        DFSIteration g = new DFSIteration(n);

        while (true) {
            System.out.println("Enter u and v values : ");
            int x = sc.nextInt();
            int y = sc.nextInt();
            g.addEdge(x, y);
            System.out.print("Enter -1");
            int val = sc.nextInt();
            if (val == -1){
                break;
            }
        }
        g.display();
        int x = sc.nextInt();
        boolean visited[] = new boolean[n];
        List<Integer> ans = g.dfs(x,visited);
        for (int z : ans){
            System.out.print(z+" ");
        }
        sc.close();
    }
}