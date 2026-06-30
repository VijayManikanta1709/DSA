import java.util.Scanner;
public class AdjacencyMatrixDFS{
    int M[][],n;
    AdjacencyMatrixDFS(int n){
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
    public void dfs(int s,boolean visited[]){
        System.out.println(s+" ");
        visited[s]=true;
        for(int i = 0 ; i<n ; i++){
            if (M[s][i]==1 && !visited[i]){
                dfs(i,visited);
            }
        }
    }
    public static void main(String args[]){
        Scanner sc = new Scanner(System.in);
        System.out.println(" Enter no.of vertices");
        int n = sc.nextInt();
        AdjacencyMatrixDFS g = new AdjacencyMatrixDFS(n);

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
        g.dfs(x,visited);
        sc.close();
    }
}