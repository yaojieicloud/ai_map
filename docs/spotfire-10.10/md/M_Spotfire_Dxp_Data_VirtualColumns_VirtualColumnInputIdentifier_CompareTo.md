# VirtualColumnInputIdentifierCompareTo Method

| VirtualColumnInputIdentifierCompareTo Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Compares this instance with a specified[VirtualColumnInputIdentifier](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputIdentifier.md).Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public int CompareTo( VirtualColumnInputIdentifier other )
```

##### Parameters
otherType:[Spotfire.Dxp.Data.VirtualColumnsVirtualColumnInputIdentifier](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputIdentifier.md)The object to compare this object to.
##### Return Value
Type:Int32A 32-bit signed integer indicating the lexical relationship between 

            the two comparands.Value Condition Less than zero This instance is 

            less than value. Zero This instance is equal to value. Greater than 

            zero This instance is greater than value.-or- value is null.
##### Implements
IComparableTCompareTo(T)
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VirtualColumnInputIdentifier Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputIdentifier.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)