# IDependentAccumulatorBind Method

| IDependentAccumulatorBind Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
When all the dependent values are calculated by the accumulators

            the results are sent to this method in the same order as specified

            in the[GetDependencies(Int32)](M_Spotfire_Dxp_Data_Computations_IDependentAccumulator_GetDependencies.md)method.Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IDependentAccumulator Interface](T_Spotfire_Dxp_Data_Computations_IDependentAccumulator.md)[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)