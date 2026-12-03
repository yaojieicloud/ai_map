# VirtualColumnInputIdentifierCompareTo Method

| VirtualColumnInputIdentifierCompareTo Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Compares this instance with a specified[VirtualColumnInputIdentifier](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputIdentifier.md).Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VirtualColumnInputIdentifier Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputIdentifier.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)