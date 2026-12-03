# PreferenceObjectTValueChanged Event

| PreferenceObjectTValueChanged Event | Spotfire 15.1 API Reference |
| --- | --- |
Occurs when the value of this object is changed.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PreferenceObjectT Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)