# IDependentAccumulatorGetDependencies Method

| IDependentAccumulatorGetDependencies Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A list of the names of all the accumulators (methods) that

            this accumulator is dependent on. The names are the same as the

            names of the aggregation methods that created the accumulators.Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[IDependentAccumulator Interface](T_Spotfire_Dxp_Data_Computations_IDependentAccumulator.md)[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)