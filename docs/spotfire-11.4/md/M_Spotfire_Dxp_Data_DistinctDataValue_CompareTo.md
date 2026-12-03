# DistinctDataValueCompareTo Method

| DistinctDataValueCompareTo Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Compares the current object to another[DistinctDataValue](T_Spotfire_Dxp_Data_DistinctDataValue.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DistinctDataValue Class](T_Spotfire_Dxp_Data_DistinctDataValue.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)