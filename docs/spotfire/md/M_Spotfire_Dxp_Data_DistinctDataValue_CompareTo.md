# DistinctDataValueCompareTo Method

| DistinctDataValueCompareTo Method | Spotfire 15.1 API Reference |
| --- | --- |
Compares the current object to another[DistinctDataValue](T_Spotfire_Dxp_Data_DistinctDataValue.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public int CompareTo( DistinctDataValue other )
```

##### Parameters
otherType:[Spotfire.Dxp.DataDistinctDataValue](T_Spotfire_Dxp_Data_DistinctDataValue.md)An[DistinctDataValue](T_Spotfire_Dxp_Data_DistinctDataValue.md)to compare with this object.
##### Return Value
Type:Int32A 32-bit signed integer that indicates the relative order of the objects being compared. 

            The return value has the following meanings: A Value Less than zero; This object is less than the other parameter.

            Zero; This object is equal to other. Greater than zero; This object is greater than other.
DistinctDataValues constructed from objects of diffrent type will not be considered equal and never return zero.

##### Implements
IComparableTCompareTo(T)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DistinctDataValue Class](T_Spotfire_Dxp_Data_DistinctDataValue.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)