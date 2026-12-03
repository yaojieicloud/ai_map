# PreferencePropertyTOnValueChanged Method

| PreferencePropertyTOnValueChanged Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Use this method to report changes that may have occurred inside of

            an mutable property value. The[Save](M_Spotfire_Dxp_Framework_Preferences_PreferenceBase_Save.md)must be used to persist the changes.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void OnValueChanged()
```

## Remarks

---
Not reporting changes for mutable value types will leave the 

            Preferences Framework unaware of the changes and results in the new 

            value not being persisted.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PreferencePropertyT Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)