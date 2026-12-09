// Q10: Liang-Barsky line clipping, compared with Cohen-Sutherland
#include <graphics.h>
#include <iostream>
#include <cmath>
using namespace std;

float xmin, ymin, xmax, ymax;

void drawLine(float x1, float y1, float x2, float y2, int color) {
    setcolor(color);
    line(320 + round(x1), 240 - round(y1), 320 + round(x2), 240 - round(y2));
}

// returns number of arithmetic operations (+ - * /) used
int liangBarsky(float x1, float y1, float x2, float y2) {
    float dx = x2 - x1, dy = y2 - y1;
    float p[4] = {-dx, dx, -dy, dy};
    float q[4] = {x1 - xmin, xmax - x1, y1 - ymin, ymax - y1};
    int ops = 6;                 // dx, dy and four q values
    float u1 = 0, u2 = 1;

    cout << "k\tp\tq\n";
    for (int k = 0; k < 4; k++)
        cout << k + 1 << "\t" << p[k] << "\t" << q[k] << endl;

    for (int k = 0; k < 4; k++) {
        if (p[k] == 0) {         // line parallel to this edge
            if (q[k] < 0) {
                cout << "Liang-Barsky: REJECTED\n";
                return ops;
            }
        } else {
            float r = q[k] / p[k];
            ops++;
            if (p[k] < 0) {      // entering
                if (r > u1) u1 = r;
            } else {             // leaving
                if (r < u2) u2 = r;
            }
        }
    }

    if (u1 > u2) {
        cout << "Liang-Barsky: REJECTED\n";
        return ops;
    }

    float nx1 = x1, ny1 = y1, nx2 = x2, ny2 = y2;
    if (u1 > 0) {
        nx1 = x1 + u1 * dx;
        ny1 = y1 + u1 * dy;
        ops += 4;
    }
    if (u2 < 1) {
        nx2 = x1 + u2 * dx;
        ny2 = y1 + u2 * dy;
        ops += 4;
    }

    cout << "u1 = " << u1 << ", u2 = " << u2 << endl;
    if (u1 == 0 && u2 == 1)
        cout << "Liang-Barsky: ACCEPTED\n";
    else
        cout << "Liang-Barsky: CLIPPED to (" << nx1 << ", " << ny1
             << ") - (" << nx2 << ", " << ny2 << ")\n";
    drawLine(nx1, ny1, nx2, ny2, YELLOW);
    return ops;
}

int getCode(float x, float y) {
    int code = 0;
    if (x < xmin) code |= 1;
    if (x > xmax) code |= 2;
    if (y < ymin) code |= 4;
    if (y > ymax) code |= 8;
    return code;
}

// only counts the operations of Cohen-Sutherland
int cohenSutherland(float x1, float y1, float x2, float y2) {
    int ops = 0;
    int c1 = getCode(x1, y1), c2 = getCode(x2, y2);
    while ((c1 | c2) != 0 && (c1 & c2) == 0) {
        int c = c1 ? c1 : c2;
        float x, y;
        if (c & 8) {
            x = x1 + (x2 - x1) * (ymax - y1) / (y2 - y1);
            y = ymax;
        } else if (c & 4) {
            x = x1 + (x2 - x1) * (ymin - y1) / (y2 - y1);
            y = ymin;
        } else if (c & 2) {
            y = y1 + (y2 - y1) * (xmax - x1) / (x2 - x1);
            x = xmax;
        } else {
            y = y1 + (y2 - y1) * (xmin - x1) / (x2 - x1);
            x = xmin;
        }
        ops += 6;     // 4 add/subtract, 1 multiply, 1 divide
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
    return ops;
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

    int totalLB = 0, totalCS = 0;
    for (int i = 1; i <= n; i++) {
        float x1, y1, x2, y2;
        cout << "\nLine " << i << " (x1 y1 x2 y2): ";
        cin >> x1 >> y1 >> x2 >> y2;
        drawLine(x1, y1, x2, y2, RED);
        int lb = liangBarsky(x1, y1, x2, y2);
        int cs = cohenSutherland(x1, y1, x2, y2);
        cout << "Operations -> Liang-Barsky: " << lb
             << ", Cohen-Sutherland: " << cs << endl;
        totalLB += lb;
        totalCS += cs;
    }

    cout << "\nTotal operations -> Liang-Barsky: " << totalLB
         << ", Cohen-Sutherland: " << totalCS << endl;

    getch();
    closegraph();
    return 0;
}
