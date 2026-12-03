# BinaryLargeObjectIComparableCompareTo Method

| BinaryLargeObjectIComparableCompareTo Method | Spotfire 15.1 API Reference |
| --- | --- |
Compares the current instance with another object of the same type and returns an integer that indicates whether the current instance precedes, follows, or occurs in the same position in the sort order as the other object.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
int IComparable.CompareTo( Object obj )
```

##### Parameters
objType:SystemObjectAn object to compare with this instance.
##### Return Value
Type:Int32A value that indicates the relative order of the objects being compared. The return value has these meanings: Value Meaning Less than zero This instance precedesobjin the sort order. Zero This instance occurs in the same position in the sort order asobj. Greater than zero This instance followsobjin the sort order.
##### Implements
IComparableCompareTo(Object)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[BinaryLargeObject Class](T_Spotfire_Dxp_Data_BinaryLargeObject.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)