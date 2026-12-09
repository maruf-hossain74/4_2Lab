// Q8: X-shear, Y-shear and combined XY shear of a rectangle
#include <graphics.h>
#include <iostream>
#include <cmath>
using namespace std;

void drawShape(float x[4], float y[4], int color) {
    setcolor(color);
    for (int i = 0; i < 4; i++) {
        int j = (i + 1) % 4;
        line(320 + round(x[i]), 240 - round(y[i]),
             320 + round(x[j]), 240 - round(y[j]));
    }
}

void shear(const char *title, float shx, float shy, float x[4], float y[4]) {
    float M[3][3] = {{1, shx, 0}, {shy, 1, 0}, {0, 0, 1}};
    float nx[4], ny[4];

    cout << "\n--- " << title << " ---\nMatrix:\n";
    for (int i = 0; i < 3; i++)
        cout << M[i][0] << "\t" << M[i][1] << "\t" << M[i][2] << endl;

    cout << "New corners:\n";
    for (int i = 0; i < 4; i++) {
        nx[i] = M[0][0] * x[i] + M[0][1] * y[i] + M[0][2];
        ny[i] = M[1][0] * x[i] + M[1][1] * y[i] + M[1][2];
        cout << "(" << nx[i] << ", " << ny[i] << ")\n";
    }

    cleardevice();
    setcolor(DARKGRAY);
    line(0, 240, 639, 240);
    line(320, 0, 320, 479);
    drawShape(x, y, WHITE);      // original
    drawShape(nx, ny, YELLOW);   // sheared
    setcolor(WHITE);
    outtextxy(10, 10, (char*)title);
    outtextxy(10, 30, (char*)"White: original, Yellow: sheared");
}

int main() {
    float x[4], y[4];
    cout << "Enter 4 corners of the rectangle in order (x y):\n";
    for (int i = 0; i < 4; i++)
        cin >> x[i] >> y[i];

    initwindow(640, 480);

    int choice;
    do {
        cout << "\n===== MENU =====\n";
        cout << "1. X-shear\n";
        cout << "2. Y-shear\n";
        cout << "3. Combined XY shear\n";
        cout << "4. Exit\n";
        cout << "Enter your choice: ";
        cin >> choice;

        if (choice == 1) {
            float shx;
            cout << "Enter x-shear factor: ";
            cin >> shx;
            shear("X-shear", shx, 0, x, y);
        }
        else if (choice == 2) {
            float shy;
            cout << "Enter y-shear factor: ";
            cin >> shy;
            shear("Y-shear", 0, shy, x, y);
        }
        else if (choice == 3) {
            float shx, shy;
            cout << "Enter x-shear and y-shear factors (shx shy): ";
            cin >> shx >> shy;
            shear("Combined XY shear", shx, shy, x, y);
        }
        else if (choice != 4) {
            cout << "Invalid choice, try again\n";
        }
    } while (choice != 4);

    closegraph();
    return 0;
}
