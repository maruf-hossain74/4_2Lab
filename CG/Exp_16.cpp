
#include <iostream>
#include <graphics.h>
#include <conio.h>
using namespace std;

int depth[700][900];
int color[700][900];

int main() {
    int n, x[10][3], y[10][3], z[10][3];

    int colors[] = {RED, GREEN, BLUE, YELLOW, CYAN,
                    MAGENTA, WHITE, LIGHTGREEN, LIGHTRED, LIGHTBLUE};

    cout << "Enter number of triangles: ";
    cin >> n;

    if (n < 1 || n > 10) {
        cout << "Enter 1 to 10 triangles.";
        return 0;
    }

    // Input all vertices
    for (int i = 0; i < n; i++) {
        cout << "\nTriangle " << i+1 << "\n";

        for (int j = 0; j < 3; j++) {
            cout << "Enter vertex " << j+1 << " (x y z): ";
            cin >> x[i][j] >> y[i][j] >> z[i][j];
        }
    }

    // Initialize buffers
    for (int i = 0; i < 700; i++)
        for (int j = 0; j < 900; j++) {
            depth[i][j] = 9999;
            color[i][j] = BLACK;
        }

    // Z-Buffer calculation
    for (int k = 0; k < n; k++) {

        double area = (x[k][1]-x[k][0])*(y[k][2]-y[k][0])
                    - (y[k][1]-y[k][0])*(x[k][2]-x[k][0]);

        if (area == 0) continue;

        for (int py = 0; py < 700; py++) {
            for (int px = 0; px < 900; px++) {

                double X = px - 450;
                double Y = 350 - py;

                double w1 = ((x[k][1]-X)*(y[k][2]-Y)
                           - (y[k][1]-Y)*(x[k][2]-X)) / area;

                double w2 = ((x[k][2]-X)*(y[k][0]-Y)
                           - (y[k][2]-Y)*(x[k][0]-X)) / area;

                double w3 = 1 - w1 - w2;

                if (w1 >= 0 && w2 >= 0 && w3 >= 0) {
                    double zValue = w1*z[k][0]
                                  + w2*z[k][1]
                                  + w3*z[k][2];

                    if (zValue < depth[py][px]) {
                        depth[py][px] = zValue;
                        color[py][px] = colors[k];
                    }
                }
            }
        }
    }

    // Display output
    initwindow(900, 700, "Z-Buffer Algorithm");

    for (int i = 0; i < 700; i++)
        for (int j = 0; j < 900; j++)
            if (color[i][j] != BLACK)
                putpixel(j, i, color[i][j]);

    getch();
    closegraph();

    return 0;
}
