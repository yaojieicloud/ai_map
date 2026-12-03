# PreferencePropertyTOnValueChanged Method

| PreferencePropertyTOnValueChanged Method | Spotfire 15.1 API Reference |
| --- | --- |
Use this method to report changes that may have occurred inside of

            an mutable property value. The[Save](M_Spotfire_Dxp_Framework_Preferences_PreferenceBase_Save.md)must be used to persist the changes.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PreferencePropertyT Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)