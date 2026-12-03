# PreferenceObjectTValueChanged Event

| PreferenceObjectTValueChanged Event | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Occurs when the value of this object is changed.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public event EventHandler<PreferenceObjectValueChangedEventArgs<T>> ValueChanged
```

##### Value
Type:SystemEventHandler[PreferenceObjectValueChangedEventArgs](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectValueChangedEventArgs_1.md)[T](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)
## Remarks

---
The event is not raised when the internal state of the value object

            changes.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PreferenceObjectT Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)