"use client";

import {useMutation, useQuery, useQueryClient} from "@tanstack/react-query";
import {Bell, Loader2} from "lucide-react";
import {useMemo} from "react";
import {useLocale} from "next-intl";

import {DashboardShell} from "@/components/dashboard/dashboard-shell";
import {type DashboardNavItem} from "@/components/dashboard/dashboard-sidebar";
import {Button} from "@/components/ui/button";
import {useAuthSession} from "@/hooks/use-auth-session";
import {fetchNotifications, markNotificationRead} from "@/lib/api";
import {getDashboardCopy} from "@/lib/dashboard-copy";
import type {AppLocale} from "@/i18n/routing";
import type {AppNotification} from "@/lib/types";

function formatNotificationMessage(notification: AppNotification, locale: AppLocale): string {
  const actor = notification.actor_user_name || "Someone";
  
  const translations: Record<AppLocale, Record<string, string>> = {
    en: {
      expert_approved: "Your expert application has been approved.",
      expert_rejected: "Your expert application has been rejected.",
      post_like: `${actor} liked your post.`,
      post_comment: `${actor} commented on your post.`,
      comment_reply: `${actor} replied to your comment.`,
      comment_like: `${actor} liked your comment.`,
      friend_request: `${actor} sent you a friend request.`,
      friend_accept: `${actor} accepted your friend request.`,
      direct_message: `${actor} sent you a direct message.`
    },
    ar: {
      expert_approved: "تمت الموافقة على طلبك للانضمام كخبير.",
      expert_rejected: "تم رفض طلبك للانضمام كخبير.",
      post_like: `أعجب ${actor} بمنشورك.`,
      post_comment: `علق ${actor} على منشورك.`,
      comment_reply: `رد ${actor} على تعليقك.`,
      comment_like: `أعجب ${actor} بتعليقك.`,
      friend_request: `أرسل لك ${actor} طلب صداقة.`,
      friend_accept: `قبل ${actor} طلب الصداقة الخاص بك.`,
      direct_message: `أرسل لك ${actor} رسالة مباشرة.`
    },
    es: {
      expert_approved: "Su solicitud de experto ha sido aprobada.",
      expert_rejected: "Su solicitud de experto ha sido rechazada.",
      post_like: `A ${actor} le gustó tu publicación.`,
      post_comment: `${actor} comentó en tu publicación.`,
      comment_reply: `${actor} respondió a tu comentario.`,
      comment_like: `A ${actor} le gustó tu comentario.`,
      friend_request: `${actor} te envió una solicitud de amistad.`,
      friend_accept: `${actor} aceptó tu solicitud de amistad.`,
      direct_message: `${actor} te envió un mensaje directo.`
    },
    hi: {
      expert_approved: "आपका विशेषज्ञ आवेदन स्वीकृत कर दिया गया है।",
      expert_rejected: "आपका विशेषज्ञ आवेदन अस्वीकार कर दिया गया है।",
      post_like: `${actor} ने आपकी पोस्ट को लाइक किया।`,
      post_comment: `${actor} ने आपकी पोस्ट पर कमेंट किया।`,
      comment_reply: `${actor} ने आपके कमेंट का जवाब दिया।`,
      comment_like: `${actor} ने आपके कमेंट को लाइक किया।`,
      friend_request: `${actor} ने आपको फ्रेंड रिक्वेस्ट भेजी।`,
      friend_accept: `${actor} ने आपकी फ्रेंड रिक्वेस्ट स्वीकार कर ली।`,
      direct_message: `${actor} ने आपको एक सीधा संदेश भेजा।`
    },
    zh: {
      expert_approved: "您的专家申请已被批准。",
      expert_rejected: "您的专家申请已被拒绝。",
      post_like: `${actor} 赞了您的帖子。`,
      post_comment: `${actor} 评论了您的帖子。`,
      comment_reply: `${actor} 回复了您的评论。`,
      comment_like: `${actor} 赞了您的评论。`,
      friend_request: `${actor} 向您发送了好友请求。`,
      friend_accept: `${actor} 接受了您的好友请求。`,
      direct_message: `${actor} 向您发送了私信。`
    }
  };

  const localizedMap = translations[locale] || translations.en;
  return localizedMap[notification.kind] || notification.message;
}

export function NotificationsPage() {
  const queryClient = useQueryClient();
  const locale = useLocale() as AppLocale;
  const copy = getDashboardCopy(locale).notifications;
  const {token} = useAuthSession();
  const navItems = useMemo<DashboardNavItem[]>(() => [], []);

  const notificationsQuery = useQuery({
    queryKey: ["notifications", token],
    queryFn: async () => fetchNotifications(token ?? ""),
    enabled: Boolean(token)
  });

  const readMutation = useMutation({
    mutationFn: async (notificationId: string) => markNotificationRead({token: token ?? "", notificationId}),
    onSuccess: async () => {
      await queryClient.invalidateQueries({queryKey: ["notifications"]});
    }
  });

  return (
    <DashboardShell
      navItems={navItems}
      activeSection="notifications"
      topBarLead={
        <div className="inline-flex items-center gap-2 rounded-full border border-emerald-500/20 bg-emerald-500/10 px-3 py-1 text-xs font-semibold uppercase tracking-[0.18em] text-emerald-700 dark:text-emerald-300">
          <Bell className="h-3.5 w-3.5" />
          {copy.lead}
        </div>
      }
      contentClassName="overflow-auto"
    >
      <section className="rounded-[1.75rem] border border-[var(--card-border)] bg-[var(--card-bg)] p-6 shadow-[0_24px_60px_rgba(15,23,42,0.08)]">
        {!notificationsQuery.data ? (
          <div className="flex min-h-[280px] items-center justify-center text-[var(--text-secondary)]">
            <Loader2 className="mr-2 h-5 w-5 animate-spin" />
            {copy.loading}
          </div>
        ) : notificationsQuery.data.length === 0 ? (
          <div className="rounded-2xl border border-dashed border-[var(--card-border)] bg-[var(--bg-secondary)] px-4 py-10 text-center text-sm text-[var(--text-secondary)]">
            {copy.empty}
          </div>
        ) : (
          <div className="space-y-4">
            {notificationsQuery.data.map((notification) => (
              <article
                key={notification.id}
                className={`rounded-2xl border p-4 ${notification.is_read ? "border-[var(--card-border)] bg-[var(--bg-secondary)]" : "border-emerald-500/25 bg-emerald-500/10"}`}
              >
                <div className="flex flex-wrap items-start justify-between gap-3">
                  <div>
                    <p className="font-semibold text-[var(--text-primary)]">{formatNotificationMessage(notification, locale)}</p>
                    <p className="mt-1 text-xs text-[var(--text-tertiary)]">{new Date(notification.created_at).toLocaleString()}</p>
                  </div>
                  {!notification.is_read ? (
                    <Button type="button" variant="secondary" size="sm" className="rounded-xl" onClick={() => readMutation.mutate(notification.id)}>
                      {copy.markRead}
                    </Button>
                  ) : null}
                </div>
              </article>
            ))}
          </div>
        )}
      </section>
    </DashboardShell>
  );
}

