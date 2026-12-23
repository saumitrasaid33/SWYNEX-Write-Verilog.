// SWYNEX VLSI Design Internship - Task 02
// Digital Controller: combinational implementation of Task 01 logic.
// Boolean equation: Y = (~reset) & enable & input_a & input_b

module digital_controller (
    input  wire reset,       // Active-HIGH reset; forces output LOW
    input  wire enable,      // Active-HIGH enable
    input  wire input_a,     // 1-bit binary input
    input  wire input_b,     // 1-bit binary input
    output wire y            // Combinational output
);

    assign y = (~reset) & enable & input_a & input_b;

endmodule
