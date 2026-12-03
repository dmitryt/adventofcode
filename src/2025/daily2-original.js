function minimumMoves(grid) {
    let zeros = [];
    let extras = [];
    let minMoves = Infinity;

    let totalStones = grid.reduce((sum, row) => sum + row.reduce((a, b) => a + b, 0), 0);
    if (totalStones !== 9) {
        return -1;
    }

    function solve(i, count) {
        if (i >= zeros.length) {
            minMoves = Math.min(minMoves, count);
            return;
        }
        for (let k = 0; k < extras.length; k++) {
            if (extras[k][2] !== 0) {
                extras[k][2] -= 1;
                solve(i + 1, Math.abs(extras[k][0] - zeros[i][0]) + Math.abs(extras[k][1] - zeros[i][1]) + count);
                extras[k][2] += 1;
            }
        }
    }
    for (let x = 0; x < 3; x++) {
        for (let y = 0; y < 3; y++) {
            if (grid[x][y] === 0) {
                zeros.push([x, y]);
            } else if (grid[x][y] > 1) {
                extras.push([x, y, grid[x][y] - 1]);
            }
        }
    }

    if (zeros.length === 0) {
        return 0;
    }

    solve(0, 0);
    return minMoves;
}

// Helper function to draw 2D array (for testing purposes)
function draw2DArray(arr) {

    for (let i = 0; i < arr.length; i++) {
        console.log("\t"+arr[i].join(' | '));
    }

}

// Driver code
function main() {
    const grids = [
        [
            [1, 1, 1],
            [1, 2, 3],
            [0, 0, 0]
        ],
        [
            [8, 1, 0],
            [0, 0, 0],
            [0, 0, 0]
        ],
        [
            [2, 2, 2],
            [1, 1, 1],
            [0, 0, 0]
        ],
        [
            [3, 0, 0],
            [3, 0, 0],
            [3, 0, 0]
        ],
        [
            [1, 0, 1],
            [3, 0, 0],
            [0, 4, 0]
        ]
    ];

    for (let i = 0; i < grids.length; i++) {
        console.log((i + 1) + ".\tInput grid:");
        draw2DArray(grids[i]);
        console.log("\n\tMinimum number of moves: " + minimumMoves(grids[i]));
        console.log("-".repeat(100));
    }
}

main();
