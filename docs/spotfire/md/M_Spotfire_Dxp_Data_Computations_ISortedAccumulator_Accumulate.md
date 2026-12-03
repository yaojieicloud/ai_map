# ISortedAccumulatorAccumulate Method

| ISortedAccumulatorAccumulate Method | Spotfire 15.1 API Reference |
| --- | --- |
This method will be called once and provides a sorted list

            of all values for this iteration.Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ISortedAccumulator Interface](T_Spotfire_Dxp_Data_Computations_ISortedAccumulator.md)[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)