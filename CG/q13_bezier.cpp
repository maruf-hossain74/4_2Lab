// Q13: Cubic Bezier curve using Bernstein blending functions
#include <graphics.h>
#include <iostream>
#include <cmath>
using namespace std;

float bernstein(int i, float t) {
    float s = 1 - t;
    if (i == 0) return s * s * s;
    if (i == 1) return 3 * t * s * s;
    if (i == 2) return 3 * t * t * s;
    return t * t * t;
}

void drawCurve(float px[4], float py[4], int color) {
    setcolor(DARKGRAY);                  // control polygon
    for (int i = 0; i < 3; i++)
        line(320 + px[i], 240 - py[i], 320 + px[i + 1], 240 - py[i + 1]);

    setcolor(color);
    for (int i = 0; i < 4; i++)          // control points
        circle(320 + px[i], 240 - py[i], 3);

    for (int s = 0; s <= 1000; s++) {
        float t = s / 1000.0;
        float x = 0, y = 0;
        for (int i = 0; i < 4; i++) {
            x += bernstein(i, t) * px[i];
            y += bernstein(i, t) * py[i];
        }
        putpixel(320 + round(x), 240 - round(y), color);
    }
}

void plotBlending() {
    int colors[4] = {RED, GREEN, CYAN, YELLOW};
    const char *names[4] = {"B0", "B1", "B2", "B3"};

    setcolor(WHITE);
    line(70, 400, 570, 400);             // t axis
    line(70, 400, 70, 80);               // value axis
    outtextxy(65, 410, (char*)"0");
    outtextxy(565, 410, (char*)"t = 1");
    outtextxy(50, 90, (char*)"1");

    for (int i = 0; i < 4; i++) {
        setcolor(colors[i]);
        outtextxy(590, 100 + 20 * i, (char*)names[i]);
        for (int s = 0; s <= 500; s++) {
            float t = s / 500.0;
            putpixel(70 + s, 400 - round(300 * bernstein(i, t)), colors[i]);
        }
    }
}

int main() {
    float px[4], py[4];
    cout << "Enter 4 control points (x y):\n";
    for (int i = 0; i < 4; i++)
        cin >> px[i] >> py[i];

    initwindow(640, 480);

    int choice;
    do {
        cout << "\n===== MENU =====\n";
        cout << "1. Draw Bezier curve\n";
        cout << "2. Plot the four blending functions\n";
        cout << "3. Move one control point and show its effect\n";
        cout << "4. Exit\n";
        cout << "Enter your choice: ";
        cin >> choice;

        if (choice == 1) {
            cleardevice();
            drawCurve(px, py, YELLOW);
            setcolor(WHITE);
            outtextxy(10, 10, (char*)"Bezier curve");
        }
        else if (choice == 2) {
            cleardevice();
            plotBlending();
            setcolor(WHITE);
            outtextxy(10, 10, (char*)"Blending functions B0 to B3");
        }
        else if (choice == 3) {
            int k;
            float nx, ny;
            cout << "Which control point to move (0-3)? ";
            cin >> k;
            if (k < 0 || k > 3) k = 1;
            cout << "New position (x y): ";
            cin >> nx >> ny;

            cleardevice();
            drawCurve(px, py, WHITE);        // old curve
            px[k] = nx;
            py[k] = ny;
            drawCurve(px, py, YELLOW);       // new curve
            setcolor(WHITE);
            outtextxy(10, 10, (char*)"White: old curve, Yellow: after moving point");
        }
        else if (choice != 4) {
            cout << "Invalid choice, try again\n";
        }
    } while (choice != 4);

    closegraph();
    return 0;
}
