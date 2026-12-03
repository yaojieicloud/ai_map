# IDependentAccumulatorGetDependencies Method

| IDependentAccumulatorGetDependencies Method | Spotfire 15.1 API Reference |
| --- | --- |
A list of the names of all the accumulators (methods) that

            this accumulator is dependent on. The names are the same as the

            names of the aggregation methods that created the accumulators.Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
IList<string> GetDependencies( int argumentIndex )
```

##### Parameters
argumentIndexType:SystemInt32Index of the argument.
##### Return Value
Type:IListStringA list of method names.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[IDependentAccumulator Interface](T_Spotfire_Dxp_Data_Computations_IDependentAccumulator.md)[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)