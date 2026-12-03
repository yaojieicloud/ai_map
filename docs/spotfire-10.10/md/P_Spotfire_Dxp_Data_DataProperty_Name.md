# DataPropertyName Property

| DataPropertyName Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the name of the data property.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataProperty Class](T_Spotfire_Dxp_Data_DataProperty.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)