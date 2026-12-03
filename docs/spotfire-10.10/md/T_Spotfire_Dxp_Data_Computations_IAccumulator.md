# IAccumulator Interface

| IAccumulator Interface | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This is the interface that aCustomAggregationMethodimplement to perform

            the actual calculation. The accumulator is created in a factory method

            on theCustomAggregationMethodclass. Before the calculation starts the[Initialize](M_Spotfire_Dxp_Data_Computations_IAccumulator_Initialize.md)method is called and when the calculation is complete then the[Terminate](M_Spotfire_Dxp_Data_Computations_IAccumulator_Terminate.md)method is called terminate the calculation  

            allowing the[Result](P_Spotfire_Dxp_Data_Computations_IAccumulator_Result.md)property to be used to retrieve the result.Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public interface IAccumulator
```

The IAccumulator type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Result](P_Spotfire_Dxp_Data_Computations_IAccumulator_Result.md) | Gets the result value after the calculation is finished. This property is only retrieved after the Terminate call. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Initialize](M_Spotfire_Dxp_Data_Computations_IAccumulator_Initialize.md) | Initializes the accumulator. This method is called before the calculation starts. This method can be called multiple times on the same instance and the accumulator should reset internal state after each call. |
|   | [Terminate](M_Spotfire_Dxp_Data_Computations_IAccumulator_Terminate.md) | Stops the calculations and calculates the result value. |
Top
## Remarks

---
All useful implementors of this interface should also implement one or more of the[IIterativeAccumulator](T_Spotfire_Dxp_Data_Computations_IIterativeAccumulator.md),[IDependentAccumulator](T_Spotfire_Dxp_Data_Computations_IDependentAccumulator.md)and[ISortedAccumulator](T_Spotfire_Dxp_Data_Computations_ISortedAccumulator.md)interfaces.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)