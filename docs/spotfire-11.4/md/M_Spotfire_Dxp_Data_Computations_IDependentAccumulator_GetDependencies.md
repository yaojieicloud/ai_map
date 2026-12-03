# IDependentAccumulatorGetDependencies Method

| IDependentAccumulatorGetDependencies Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
A list of the names of all the accumulators (methods) that

            this accumulator is dependent on. The names are the same as the

            names of the aggregation methods that created the accumulators.Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IDependentAccumulator Interface](T_Spotfire_Dxp_Data_Computations_IDependentAccumulator.md)[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)