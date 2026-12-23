`timescale 1ns/1ps

// Testbench for the SWYNEX Task 02 digital_controller module.
// Runs all 16 binary combinations from practice-data.csv.

module tb_digital_controller;

    reg reset;
    reg enable;
    reg input_a;
    reg input_b;
    wire y;

    integer pass_count;
    integer fail_count;

    digital_controller dut (
        .reset(reset),
        .enable(enable),
        .input_a(input_a),
        .input_b(input_b),
        .y(y)
    );

    task run_case;
        input [7:0] case_num;
        input reset_value;
        input enable_value;
        input a_value;
        input b_value;
        input expected_value;
        begin
            reset  = reset_value;
            enable = enable_value;
            input_a = a_value;
            input_b = b_value;
            #10;

            if (y !== expected_value) begin
                $display("FAIL T%02d: R=%b E=%b A=%b B=%b expected=%b observed=%b",
                         case_num, reset, enable, input_a, input_b, expected_value, y);
                fail_count = fail_count + 1;
            end else begin
                $display("PASS T%02d: R=%b E=%b A=%b B=%b expected=%b observed=%b",
                         case_num, reset, enable, input_a, input_b, expected_value, y);
                pass_count = pass_count + 1;
            end
        end
    endtask

    initial begin
        $dumpfile("digital_controller.vcd");
        $dumpvars(0, tb_digital_controller);

        pass_count = 0;
        fail_count = 0;

        run_case(1,  0, 0, 0, 0, 0);
        run_case(2,  0, 0, 0, 1, 0);
        run_case(3,  0, 0, 1, 0, 0);
        run_case(4,  0, 0, 1, 1, 0);
        run_case(5,  0, 1, 0, 0, 0);
        run_case(6,  0, 1, 0, 1, 0);
        run_case(7,  0, 1, 1, 0, 0);
        run_case(8,  0, 1, 1, 1, 1);
        run_case(9,  1, 0, 0, 0, 0);
        run_case(10, 1, 0, 0, 1, 0);
        run_case(11, 1, 0, 1, 0, 0);
        run_case(12, 1, 0, 1, 1, 0);
        run_case(13, 1, 1, 0, 0, 0);
        run_case(14, 1, 1, 0, 1, 0);
        run_case(15, 1, 1, 1, 0, 0);
        run_case(16, 1, 1, 1, 1, 0);

        $display("----------------------------------------");
        $display("TOTAL PASS = %0d", pass_count);
        $display("TOTAL FAIL = %0d", fail_count);

        if (fail_count == 0)
            $display("RESULT: ALL TESTBENCH CASES PASSED");
        else
            $display("RESULT: TESTBENCH FAILED");

        $finish;
    end

endmodule
