from __future__ import annotations


class Metabolism:
    def __init__(self, buffer_size: int) -> None:
        self.inputbuffer = [0] * buffer_size
        self.outputbuffer = [0] * buffer_size
        self.inputs = [0] * (buffer_size + 1)
        self.outputs = [0] * (buffer_size + 1)
        self.iptr = -1
        self.optr = -1

    def get_inputs(self):
        self.inputs[0] = self.iptr + 1
        for i in range(self.iptr + 1):
            self.inputs[i + 1] = self.inputbuffer[i]
        return self.inputs

    def get_outputs(self):
        self.outputs[0] = self.optr + 1
        for i in range(self.optr + 1):
            self.outputs[i + 1] = self.outputbuffer[i]
        return self.outputs

    def put_input_value(self, val: int) -> None:
        self.iptr += 1
        self.inputbuffer[self.iptr] = val

    def put_output_value(self, val: int) -> None:
        self.optr += 1
        self.outputbuffer[self.optr] = val

    def get_input_size(self) -> int:
        return self.iptr + 1

    def get_output_size(self) -> int:
        return self.optr + 1

    def get_buffer_size(self) -> int:
        return len(self.inputbuffer)

    def clear(self) -> None:
        self.iptr = -1
        self.optr = -1

    def is_input_full(self) -> bool:
        return self.iptr == len(self.inputbuffer) - 1

    def is_output_full(self) -> bool:
        return self.optr == len(self.outputbuffer) - 1

    def __str__(self) -> str:
        inputs = self.get_inputs()
        outputs = self.get_outputs()
        inputs_str = ",".join(str(inputs[i + 1]) for i in range(inputs[0]))
        outputs_str = ",".join(str(outputs[i + 1]) for i in range(outputs[0]))
        return f"Inputs:{inputs_str} Outputs:{outputs_str}\n"
