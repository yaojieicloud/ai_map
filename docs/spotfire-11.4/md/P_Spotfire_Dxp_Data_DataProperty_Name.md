# DataPropertyName Property

| DataPropertyName Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the name of the data property.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataProperty Class](T_Spotfire_Dxp_Data_DataProperty.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)