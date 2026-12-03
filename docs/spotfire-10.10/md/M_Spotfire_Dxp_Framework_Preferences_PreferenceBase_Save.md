# PreferenceBaseSave Method

| PreferenceBaseSave Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Persists all changes to the properties of this preference object.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void Save()
```

## Remarks

---
If the value type of a property is mutable, internal changes made to 

            the property must be manually reported through calls to[PreferencePropertyT](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1.md)for the property value to be

            persisted.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PreferenceBase Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)