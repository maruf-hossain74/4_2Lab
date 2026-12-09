// Q6: 2D transformations of a triangle using homogeneous coordinates (menu driven)
#include <graphics.h>
#include <iostream>
#include <cmath>
using namespace std;

// C = A * B  (3x3 matrices)
void multiply(float A[3][3], float B[3][3], float C[3][3]) {
    for (int i = 0; i < 3; i++)
        for (int j = 0; j < 3; j++) {
            C[i][j] = 0;
            for (int k = 0; k < 3; k++)
                C[i][j] += A[i][k] * B[k][j];
        }
}

// each column of the triangle is one vertex (x, y, 1)
void drawTriangle(float P[3][3], int color) {
    setcolor(color);
    for (int i = 0; i < 3; i++) {
        int j = (i + 1) % 3;
        line(320 + round(P[0][i]), 240 - round(P[1][i]),
             320 + round(P[0][j]), 240 - round(P[1][j]));
    }
}

// show very small values like -4.3e-08 as 0
float clean(float v) {
    return (fabs(v) < 0.001) ? 0 : v;
}

// print matrix at terminal, then draw original and new triangle in the window
void showResult(const char *title, float M[3][3], float P[3][3]) {
    float R[3][3];
    multiply(M, P, R);

    cout << "\n--- " << title << " ---\nTransformation matrix:\n";
    for (int i = 0; i < 3; i++)
        cout << "  " << clean(M[i][0]) << "\t" << clean(M[i][1]) << "\t" << clean(M[i][2]) << endl;
    cout << "New vertices:\n";
    for (int i = 0; i < 3; i++)
        cout << "  (" << clean(R[0][i]) << ", " << clean(R[1][i]) << ")\n";

    cleardevice();
    setcolor(DARKGRAY);
    line(0, 240, 639, 240);
    line(320, 0, 320, 479);
    drawTriangle(P, WHITE);    // original
    drawTriangle(R, YELLOW);   // transformed
    setcolor(WHITE);
    outtextxy(10, 10, (char*)title);
    outtextxy(10, 30, (char*)"White: original, Yellow: new");
}

int main() {
    float P[3][3];
    cout << "Enter 3 vertices of the triangle (x y):\n";
    for (int i = 0; i < 3; i++) {
        cin >> P[0][i] >> P[1][i];
        P[2][i] = 1;
    }

    initwindow(640, 480);

    int choice;
    do {
        cout << "\n===== MENU =====\n";
        cout << "1. Translation\n";
        cout << "2. Rotation about origin\n";
        cout << "3. Rotation about pivot point\n";
        cout << "4. Scaling\n";
        cout << "5. Exit\n";
        cout << "Enter your choice: ";
        cin >> choice;

        float M[3][3] = {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}};

        if (choice == 1) {
            float tx, ty;
            cout << "Enter translation distances (tx ty): ";
            cin >> tx >> ty;
            M[0][2] = tx;
            M[1][2] = ty;
            showResult("Translation", M, P);
        }
        else if (choice == 2) {
            float angle;
            cout << "Enter rotation angle in degrees: ";
            cin >> angle;
            float t = angle * 3.14159265 / 180;
            M[0][0] = cos(t);
            M[0][1] = -sin(t);
            M[1][0] = sin(t);
            M[1][1] = cos(t);
            showResult("Rotation about origin", M, P);
        }
        else if (choice == 3) {
            float angle, px, py;
            cout << "Enter rotation angle in degrees: ";
            cin >> angle;
            cout << "Enter pivot point (px py): ";
            cin >> px >> py;
            float t = angle * 3.14159265 / 180;

            float R[3][3] = {{(float)cos(t), (float)-sin(t), 0},
                             {(float)sin(t), (float)cos(t), 0},
                             {0, 0, 1}};
            float T1[3][3] = {{1, 0, -px}, {0, 1, -py}, {0, 0, 1}};  // move pivot to origin
            float T2[3][3] = {{1, 0, px}, {0, 1, py}, {0, 0, 1}};    // move back
            float temp[3][3];
            multiply(R, T1, temp);
            multiply(T2, temp, M);     // M = T2 * R * T1
            showResult("Rotation about pivot", M, P);
        }
        else if (choice == 4) {
            float sx, sy;
            cout << "Enter scaling factors (sx sy): ";
            cin >> sx >> sy;
            M[0][0] = sx;
            M[1][1] = sy;
            showResult("Scaling", M, P);
        }
        else if (choice != 5) {
            cout << "Invalid choice, try again\n";
        }
    } while (choice != 5);

    closegraph();
    return 0;
}
