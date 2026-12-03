# ISortedAccumulator Interface

| ISortedAccumulator Interface | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Extension of the[IAccumulator](T_Spotfire_Dxp_Data_Computations_IAccumulator.md)interface.

            This is the interface for accumulators that depend on the

            sorted rows.Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public interface ISortedAccumulator : IAccumulator
```

The ISortedAccumulator type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Result](P_Spotfire_Dxp_Data_Computations_IAccumulator_Result.md) | Gets the result value after the calculation is finished. This property is only retrieved after the Terminate call.(Inherited from[IAccumulator](T_Spotfire_Dxp_Data_Computations_IAccumulator.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Accumulate](M_Spotfire_Dxp_Data_Computations_ISortedAccumulator_Accumulate.md) | This method will be called once and provides a sorted list of all values for this iteration. |
|   | [Initialize](M_Spotfire_Dxp_Data_Computations_IAccumulator_Initialize.md) | Initializes the accumulator. This method is called before the calculation starts. This method can be called multiple times on the same instance and the accumulator should reset internal state after each call.(Inherited from[IAccumulator](T_Spotfire_Dxp_Data_Computations_IAccumulator.md).) |
|   | [Terminate](M_Spotfire_Dxp_Data_Computations_IAccumulator_Terminate.md) | Stops the calculations and calculates the result value.(Inherited from[IAccumulator](T_Spotfire_Dxp_Data_Computations_IAccumulator.md).) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)