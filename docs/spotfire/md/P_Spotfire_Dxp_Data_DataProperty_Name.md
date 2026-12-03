# DataPropertyName Property

| DataPropertyName Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the name of the data property.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public string Name { get; set; }
```

##### Property Value
Type:String
## Remarks

---
Do not use the setter of this property. It is in practice obsolete but can not be made so

            due to a bug in the compiler that does not allow setting the obsolete attribute on only the setter.

            Changing the name will effectively render it another property in many places that only recognize properties by name.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataProperty Class](T_Spotfire_Dxp_Data_DataProperty.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)