# BinaryLargeObjectIComparableCompareTo Method

| BinaryLargeObjectIComparableCompareTo Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Compares the current instance with another object of the same type and returns an integer that indicates whether the current instance precedes, follows, or occurs in the same position in the sort order as the other object.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[BinaryLargeObject Class](T_Spotfire_Dxp_Data_BinaryLargeObject.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)