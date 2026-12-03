# DistinctDataValueCompareTo Method

| DistinctDataValueCompareTo Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Compares the current object to another[DistinctDataValue](T_Spotfire_Dxp_Data_DistinctDataValue.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DistinctDataValue Class](T_Spotfire_Dxp_Data_DistinctDataValue.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)