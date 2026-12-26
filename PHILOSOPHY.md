# 谁能决定家里的光猫做什么？ | Who controls the gateway in my home?

> 任何人都不该为了弄清楚家里的设备在做什么，被迫成为逆向工程师。
>
> No one should have to become a reverse engineer just to understand what a device in their own home is doing.

我研究家里的光猫，最初只想弄清楚几件事。它把哪些关于我和家人的信息发出了家门？谁收到了？如果我选择关闭某项功能，怎么知道它真的停了？

I started looking into my home gateway with a few questions. What information about me and my family leaves our home? Who receives it? If I turn a feature off, how can I tell it actually stopped?

## 我说的「能力剥削」 | What I mean by “capability exploitation”

厂商和运营商有工程团队、技术文档和管理工具。普通用户想核实一项隐私承诺，却可能要自己学协议、读固件、找开源工具，还得承担操作失误导致全家断网的风险。

Vendors and network operators have engineering teams, documentation, and management tools. To verify a single privacy promise, a customer may have to learn network protocols, study firmware, track down open-source tools, and risk taking the whole household offline.

**我把这种安排称为「能力剥削」。** 当掌握工具的一方决定设备能做什么，又限制受影响的人独立核查和拒绝的能力，它就把验证承诺的成本和风险转嫁给了用户。技术门槛越高，越多人只能接受默认设置。

**I call this arrangement “capability exploitation.”** When the party that controls the tools decides what a device can do and limits the ability of those affected to inspect it or say no, it shifts the cost and risk of verification onto users. The higher the technical barrier, the more people are left with the default settings as their only practical choice.

这也是我使用开源工具和开源 AI 的原因。它们帮我跨过了原本很难跨过的门槛。但即使一个人从没写过一行代码，也应该能得到同样清楚的答案。

That is why I use open-source tools and open-source AI. They helped me overcome barriers I would have struggled with on my own. Someone who has never written a line of code deserves answers just as clear as mine.

## 用户对自己设备的控制权 | The right to control our own devices

我理解运营商需要诊断线路故障、修复安全漏洞。我也主张，凡是影响家庭隐私的设置，用户都应当有实质性的决定权。具体来说，我希望设备做到以下几点。

I understand why operators need to diagnose faults and deliver security fixes. I also believe users should have a meaningful say over settings that affect household privacy. Here is what I expect from a gateway.

- **说清用途。** 区分维持宽带服务所必需的功能和可选的数据采集，逐项解释原因。  
  **Explain what is necessary.** Distinguish functions essential to connectivity from optional data collection and explain each one.
- **允许拒绝。** 用户应能关闭非必要采集，保留基本宽带服务，重启后选择仍然有效。  
  **Respect refusal.** Users should be able to decline optional collection, keep basic connectivity, and have that choice survive a reboot.
- **让变更可见。** 远程修改发生后，用户应能查到谁在什么时间改了什么、为什么改，以及如何恢复可选设置。  
  **Make changes visible.** Users should be able to see who changed what remotely, when, why, and how to restore their preferences.

## 隐私审计权 | The right to audit privacy

如果我关掉了「用户体验改进」，第二天打开管理页面，我希望看到这个选择何时生效、相关上报最后一次发生在什么时候，以及还有哪些数据因何种原因继续发送。只有一个灰色的开关，我仍然无法核实承诺。

If I opt out of a “customer experience improvement” program, I want to open the dashboard the next day and see when my choice took effect, when the last related report went out, and what data still leaves the device and why. A grayed-out toggle alone gives me no way to verify the promise.

我主张用户有权查看和导出易懂、经过脱敏的审计记录，也有权选择自己信任的独立研究者或工具来核查。审计应当保护同住者的隐私，无需公开任何人的通信内容或账户凭据。

I believe users should be able to inspect and export clear, redacted audit records and choose independent researchers or tools they trust to verify them. An audit should protect everyone in the household without exposing anyone’s communications or credentials.

## 我对自己的研究要求 | What I ask of my own research

我要求厂商拿出证据，也愿意对自己的结论承担同样的责任。发现远程管理功能，只能说明设备具备这种能力。要断言某类个人信息被上传，我需要拿出能说明数据内容和接收方的证据。证据不足时，我会明确写下「尚未确认」。

I ask vendors for evidence, and I hold my own conclusions to the same standard. Finding a remote management feature establishes a capability. To claim that a particular kind of personal information was transmitted, I need evidence of what was sent and who received it. When the evidence falls short, I will say “unconfirmed.”

我只研究自己的设备或获得明确授权的设备。分享发现时，我会保护他人的隐私，隐去敏感信息，并在披露安全问题时考虑仍在使用这些设备的家庭。

I limit my research to devices I own or have explicit permission to examine. When sharing findings, I will protect others’ privacy, redact sensitive information, and consider the safety of households still using these devices.

---

**我希望有一天，家里任何人都能看懂那页设置，自己做出选择，再亲自确认选择得到了尊重。**

**I want everyone in my household to be able to read that settings page, make a choice, and verify for themselves that it was honored.**
