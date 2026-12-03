# PreferenceBaseSave Method

| PreferenceBaseSave Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Persists all changes to the properties of this preference object.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PreferenceBase Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)