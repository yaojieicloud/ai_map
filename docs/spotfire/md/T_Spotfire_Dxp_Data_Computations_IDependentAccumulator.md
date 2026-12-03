# IDependentAccumulator Interface

| IDependentAccumulator Interface | Spotfire 15.1 API Reference |
| --- | --- |
Extension of the[IAccumulator](T_Spotfire_Dxp_Data_Computations_IAccumulator.md)interface.

            This is the interface for accumulators that depend on the

            values from other accumulators to calculate the result.Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public interface IDependentAccumulator : IAccumulator
```

The IDependentAccumulator type exposes the following members.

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
|   | [Bind](M_Spotfire_Dxp_Data_Computations_IDependentAccumulator_Bind.md) | When all the dependent values are calculated by the accumulators the results are sent to this method in the same order as specified in the GetDependencies(Int32) method. |
|   | [GetDependencies](M_Spotfire_Dxp_Data_Computations_IDependentAccumulator_GetDependencies.md) | A list of the names of all the accumulators (methods) that this accumulator is dependent on. The names are the same as the names of the aggregation methods that created the accumulators. |
|   | [Initialize](M_Spotfire_Dxp_Data_Computations_IAccumulator_Initialize.md) | Initializes the accumulator. This method is called before the calculation starts. This method can be called multiple times on the same instance and the accumulator should reset internal state after each call.(Inherited from[IAccumulator](T_Spotfire_Dxp_Data_Computations_IAccumulator.md).) |
|   | [Terminate](M_Spotfire_Dxp_Data_Computations_IAccumulator_Terminate.md) | Stops the calculations and calculates the result value.(Inherited from[IAccumulator](T_Spotfire_Dxp_Data_Computations_IAccumulator.md).) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)