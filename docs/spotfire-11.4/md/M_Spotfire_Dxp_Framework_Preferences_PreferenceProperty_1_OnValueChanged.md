# PreferencePropertyTOnValueChanged Method

| PreferencePropertyTOnValueChanged Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Use this method to report changes that may have occurred inside of

            an mutable property value. The[Save](M_Spotfire_Dxp_Framework_Preferences_PreferenceBase_Save.md)must be used to persist the changes.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PreferencePropertyT Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)