# DataColumnSignatureEquals Method (DataColumnSignature)

| DataColumnSignatureEquals Method (DataColumnSignature) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Compares a signature instance to another for equality.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataColumnSignature Class](T_Spotfire_Dxp_Data_DataColumnSignature.md)Equals Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)