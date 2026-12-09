// Q1: Line drawing using (a) y = mx + c and (b) DDA
#include <graphics.h>
#include <iostream>
#include <cmath>
using namespace std;

// (0,0) is at the center of the window, y goes upward
void plot(int x, int y, int color) {
    putpixel(320 + x, 240 - y, color);
}

// (a) Direct line equation
void directLine(int x1, int y1, int x2, int y2) {
    if (x1 == x2 && y1 == y2) {                 // single point
        plot(x1, y1, WHITE);
        return;
    }
    if (abs(x2 - x1) >= abs(y2 - y1)) {         // |m| <= 1, step along x
        float m = (float)(y2 - y1) / (x2 - x1);
        float c = y1 - m * x1;
        int step = (x2 > x1) ? 1 : -1;
        for (int x = x1; x != x2 + step; x += step)
            plot(x, round(m * x + c), WHITE);
    } else {                                    // |m| > 1, step along y
        float k = (float)(x2 - x1) / (y2 - y1); // k = 1/m (0 for vertical line)
        int step = (y2 > y1) ? 1 : -1;
        for (int y = y1; y != y2 + step; y += step)
            plot(round(x1 + k * (y - y1)), y, WHITE);
    }
}

// (b) DDA algorithm (yShift moves it down so two lines can be compared)
void ddaLine(int x1, int y1, int x2, int y2, int yShift) {
    int dx = x2 - x1, dy = y2 - y1;
    int steps = (abs(dx) > abs(dy)) ? abs(dx) : abs(dy);
    float x = x1, y = y1;
    float xInc = 0, yInc = 0;
    if (steps != 0) {
        xInc = (float)dx / steps;
        yInc = (float)dy / steps;
    }
    for (int i = 0; i <= steps; i++) {
        plot(round(x), round(y) - yShift, YELLOW);
        x += xInc;
        y += yInc;
    }
}

int main() {
    int x1, y1, x2, y2;
    cout << "Enter first point (x1 y1): ";
    cin >> x1 >> y1;
    cout << "Enter second point (x2 y2): ";
    cin >> x2 >> y2;

    if (x1 == x2)
        cout << "Vertical line, slope is undefined" << endl;
    else
        cout << "Slope m = " << (float)(y2 - y1) / (x2 - x1) << endl;

    initwindow(640, 480);

    int choice;
    do {
        cout << "\n===== MENU =====\n";
        cout << "1. Direct line equation (y = mx + c)\n";
        cout << "2. DDA algorithm\n";
        cout << "3. Draw both and compare\n";
        cout << "4. Enter new points\n";
        cout << "5. Exit\n";
        cout << "Enter your choice: ";
        cin >> choice;

        if (choice >= 1 && choice <= 3) {
            cleardevice();
            setcolor(WHITE);
            line(0, 240, 639, 240);   // x axis
            line(320, 0, 320, 479);   // y axis
            if (choice == 1) {
                outtextxy(10, 10, (char*)"Direct line equation y = mx + c");
                directLine(x1, y1, x2, y2);
            } else if (choice == 2) {
                outtextxy(10, 10, (char*)"DDA algorithm");
                ddaLine(x1, y1, x2, y2, 0);
            } else {
                outtextxy(10, 10, (char*)"White: y = mx + c, Yellow: DDA (10 px down)");
                directLine(x1, y1, x2, y2);
                ddaLine(x1, y1, x2, y2, 10);
            }
        }
        else if (choice == 4) {
            cout << "Enter first point (x1 y1): ";
            cin >> x1 >> y1;
            cout << "Enter second point (x2 y2): ";
            cin >> x2 >> y2;
            if (x1 == x2)
                cout << "Vertical line, slope is undefined" << endl;
            else
                cout << "Slope m = " << (float)(y2 - y1) / (x2 - x1) << endl;
        }
        else if (choice != 5) {
            cout << "Invalid choice, try again\n";
        }
    } while (choice != 5);

    closegraph();
    return 0;
}
