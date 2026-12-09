// Q9: Cohen-Sutherland line clipping
#include <graphics.h>
#include <iostream>
#include <cmath>
using namespace std;

float xmin, ymin, xmax, ymax;

// region code bits: Top Bottom Right Left
int getCode(float x, float y) {
    int code = 0;
    if (x < xmin) code = code | 1;   // left
    if (x > xmax) code = code | 2;   // right
    if (y < ymin) code = code | 4;   // bottom
    if (y > ymax) code = code | 8;   // top
    return code;
}

void printCode(int code) {
    cout << ((code >> 3) & 1) << ((code >> 2) & 1)
         << ((code >> 1) & 1) << (code & 1);
}

void drawLine(float x1, float y1, float x2, float y2, int color) {
    setcolor(color);
    line(320 + round(x1), 240 - round(y1), 320 + round(x2), 240 - round(y2));
}

void clipLine(float x1, float y1, float x2, float y2) {
    int c1 = getCode(x1, y1);
    int c2 = getCode(x2, y2);
    cout << "Region codes: ";
    printCode(c1);
    cout << " and ";
    printCode(c2);
    cout << endl;

    bool fullyInside = (c1 == 0 && c2 == 0);

    while (true) {
        if (c1 == 0 && c2 == 0) {            // both points inside
            if (fullyInside)
                cout << "Result: ACCEPTED\n";
            else
                cout << "Result: PARTIALLY CLIPPED to (" << x1 << ", " << y1
                     << ") - (" << x2 << ", " << y2 << ")\n";
            drawLine(x1, y1, x2, y2, YELLOW);
            return;
        }
        if ((c1 & c2) != 0) {                // both on the same outer side
            cout << "Result: REJECTED\n";
            return;
        }

        int c = (c1 != 0) ? c1 : c2;         // pick an outside point
        float x, y;
        if (c & 8) {                         // top
            x = x1 + (x2 - x1) * (ymax - y1) / (y2 - y1);
            y = ymax;
        } else if (c & 4) {                  // bottom
            x = x1 + (x2 - x1) * (ymin - y1) / (y2 - y1);
            y = ymin;
        } else if (c & 2) {                  // right
            y = y1 + (y2 - y1) * (xmax - x1) / (x2 - x1);
            x = xmax;
        } else {                             // left
            y = y1 + (y2 - y1) * (xmin - x1) / (x2 - x1);
            x = xmin;
        }

        if (c == c1) {
            x1 = x;
            y1 = y;
            c1 = getCode(x1, y1);
        } else {
            x2 = x;
            y2 = y;
            c2 = getCode(x2, y2);
        }
    }
}

int main() {
    cout << "Enter window (x_min y_min x_max y_max): ";
    cin >> xmin >> ymin >> xmax >> ymax;
    int n;
    cout << "How many lines? ";
    cin >> n;

    initwindow(640, 480);
    setcolor(WHITE);
    rectangle(320 + xmin, 240 - ymax, 320 + xmax, 240 - ymin);
    outtextxy(10, 10, (char*)"Red: original, Yellow: clipped part");

    for (int i = 1; i <= n; i++) {
        float x1, y1, x2, y2;
        cout << "\nLine " << i << " (x1 y1 x2 y2): ";
        cin >> x1 >> y1 >> x2 >> y2;
        drawLine(x1, y1, x2, y2, RED);
        clipLine(x1, y1, x2, y2);
    }

    getch();
    closegraph();
    return 0;
}
