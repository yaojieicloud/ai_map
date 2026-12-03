# PreferenceObjectTValue Property

| PreferenceObjectTValue Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the value for this preference object.

            If the object is read only, aNotSupportedExceptionwill be thrown if trying to set the value.

            When the value is set the[ValueChanged](E_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1_ValueChanged.md)event will be fired.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public T Value { get; set; }
```

##### Property Value
Type:[T](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PreferenceObjectT Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)