# DataColumnSignatureEquals Method (DataColumnSignature)

| DataColumnSignatureEquals Method (DataColumnSignature) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Compares a signature instance to another for equality.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool Equals( DataColumnSignature other )
```

##### Parameters
otherType:[Spotfire.Dxp.DataDataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)Another column signature instance.
##### Return Value
Type:BooleanTrue if the signatures are equal; otherwise, false.
##### Implements
IEquatableTEquals(T)
## Remarks

---
This method does not perform a match but checks if the signature are exactly

            equal. For example if two signature are equal but one has an external name and the other

            does not then they are not considered equal.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataColumnSignature Class](T_Spotfire_Dxp_Data_DataColumnSignature.md)Equals Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)