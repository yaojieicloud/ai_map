# IDependentAccumulatorBind Method

| IDependentAccumulatorBind Method | Spotfire 15.1 API Reference |
| --- | --- |
When all the dependent values are calculated by the accumulators

            the results are sent to this method in the same order as specified

            in the[GetDependencies(Int32)](M_Spotfire_Dxp_Data_Computations_IDependentAccumulator_GetDependencies.md)method.Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
void Bind( int argumentIndex, DataValue[] accumulators )
```

##### Parameters
argumentIndexType:SystemInt32Index of the argument.accumulatorsType:[Spotfire.Dxp.DataDataValue](T_Spotfire_Dxp_Data_DataValue.md)The resulting values from the accumulators.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[IDependentAccumulator Interface](T_Spotfire_Dxp_Data_Computations_IDependentAccumulator.md)[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)