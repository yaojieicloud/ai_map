# ISortedAccumulatorAccumulate Method

| ISortedAccumulatorAccumulate Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This method will be called once and provides a sorted list

            of all values for this iteration.Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
void Accumulate( IList sortedValues )
```

##### Parameters
sortedValuesType:System.CollectionsIListA sorted list of the values for this

            iteration. The type of the values in the list is the representation type of the[DataType](T_Spotfire_Dxp_Data_DataType.md)for the 

            corresponding[IDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)argument.
## Remarks

---
For efficiencysortedValuesshould be casted to the correct generic list type.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ISortedAccumulator Interface](T_Spotfire_Dxp_Data_Computations_ISortedAccumulator.md)[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)